# -*- coding: utf-8 -*-
"""Feitiço Guiado V2 - tela "Revisar e gerar" (servidor local em 127.0.0.1:8778). Claude, 01/12/2026.
Usa o servidor de 15/11 sem alterá-lo: herda o que já existe (biblioteca, áudio, editar, remover) e acrescenta /api/v2/*."""
from __future__ import annotations
import json
import os
import queue
import sys
import threading
import time
import traceback
import webbrowser

AQUI = os.path.dirname(os.path.abspath(__file__))
PROG = os.path.dirname(AQUI)
sys.dont_write_bytecode = True
sys.path.insert(0, PROG)
import servidor as S     # noqa: E402  (o de 15/11)
import motor as M        # noqa: E402
from feitico_v2 import gerar_v2 as G, conferencia as CF, vozes as V, tijolos as T, aberturas as AB, diario as DI, config as CFG, categorias as CAT_, vozes_ab as VA, casa as CASA, grafo_feitico as GF   # noqa: E402

if os.environ.get("FEITICO_PASTA_TESTE"):          # para prints e testes: biblioteca à parte, a real não é tocada
    M.BIB = os.environ["FEITICO_PASTA_TESTE"]
    M.AUDIOS = os.path.join(M.BIB, "audios")
    M.CATALOGO = os.path.join(M.BIB, "biblioteca.json")
    DI.ARQ = os.path.join(M.BIB, "diario.jsonl")
    _D = os.path.join(M.BIB, "dados")
    CFG.ARQ = os.path.join(_D, "config.json"); CAT_.ARQ = os.path.join(_D, "categorias.json"); VA.VOTOS = os.path.join(_D, "votos_vozes.jsonl")
    VA.PRON = os.path.join(_D, "pronuncia.json"); CASA.ARQ = os.path.join(_D, "consentimentos.jsonl")
    PASTA_ROTEIROS = os.path.join(M.BIB, "roteiros_teste")
    GF.CAMINHO = os.path.join(M.BIB, "feitico.gep.sqlite")
else:
    PASTA_ROTEIROS = None
PORTA = int(os.environ.get("FEITICO_PORTA_V2", "8778"))
FILA2 = queue.Queue()
TRAB2 = {}
_LK2 = threading.Lock()
SELO = "Prática simbólica e de imaginação guiada: ferramenta de bem-estar, não substitui profissional de saúde. Não ouça dirigindo."


def _voz_da_vez(titulo):
    """voz 'mistura': alterna feminina e masculina do HIPNO·LAB pela quantidade de áudios V2 já feitos."""
    n = sum(1 for c in M.ler_catalogo() if c.get("versao_motor") == "v2")
    return V.atribuir(n + 1)[-1]


def _trabalhador2():
    while True:
        tid, ped = FILA2.get()
        with _LK2:
            TRAB2[tid].update(estado="gerando", msg="começando", inicio=time.strftime("%H:%M:%S"))
        try:
            if ped.get("voz") == "mistura":
                ped["voz"] = _voz_da_vez(ped.get("titulo"))
            item = G.gerar_audio_v2(ped, log=lambda m, *_: TRAB2[tid].update(msg=str(m)))
            _gep_sincronizar(item)
            with _LK2:
                TRAB2[tid].update(estado="pronto", msg="pronto", item=item, fim=time.strftime("%H:%M:%S"))
        except G.ConferenciaBloqueou as e:
            with _LK2:
                TRAB2[tid].update(estado="bloqueado", msg="a conferência bloqueou: " + str(e), bloqueios=e.resultado["bloqueios"])
        except Exception as e:
            traceback.print_exc()
            with _LK2:
                TRAB2[tid].update(estado="erro", msg=str(e), fim=time.strftime("%H:%M:%S"))
        FILA2.task_done()


PARES = {}          # par -> A, B, frase, amostras (as vozes só são reveladas depois do voto)
AMOSTRAS = {}       # id -> estado, arquivo, erro


def _ROT():
    return PASTA_ROTEIROS or M.ROTEIROS


def _amostra_thread(aid, voz, frase):
    import tempfile as _tf
    try:
        pasta = os.path.join(_tf.gettempdir(), "feitico_amostras", aid)
        os.makedirs(os.path.join(pasta, "reserva"), exist_ok=True)
        dic = VA.ler_pronuncia()
        wavs, _ = M._sintetizar([VA.aplicar_pronuncia(frase, dic) if dic else frase], voz, 112, pasta, lambda *a: None)
        if not wavs[0]:
            raise RuntimeError("a voz não respondeu")
        AMOSTRAS[aid].update(estado="pronta", arquivo=wavs[0])
    except Exception as e:
        AMOSTRAS[aid].update(estado="erro", erro=str(e)[:200])


def _nova_amostra(voz, frase):
    import uuid as _uu
    aid = "a" + _uu.uuid4().hex[:8]
    AMOSTRAS[aid] = {"estado": "gerando", "arquivo": None, "erro": None, "xtts": (M.TTS.PERFIS.get(voz) or {}).get("motor") == "xtts"}
    threading.Thread(target=_amostra_thread, args=(aid, voz, frase), daemon=True).start()
    return aid


def _categorias_api():
    import re as _re
    d = CAT_.carregar(M.categorias())
    cont = {}
    if os.path.isdir(_ROT()):
        for r in AB.arquivos(_ROT()):
            m = _re.search(r"^categoria:[ \t]*(.*)$", open(r, encoding="utf-8").read().partition("\n---")[0] + "\n", _re.M)
            if m:
                cont.setdefault(m.group(1).strip(), [0, 0])[0] += 1
    for c in M.ler_catalogo():
        cont.setdefault(c.get("categoria"), [0, 0])[1] += 1
    for c in d["categorias"]:
        c["roteiros"], c["audios"] = cont.get(c["rotulo"], [0, 0])
    return d


def _estado_ficha():
    try:
        e = json.load(open(r"C:\Users\Douglas\Downloads\ARCH-NEURAL 3D-MNLS v3\FORJA\EXECUTOR_SEM_CLAUDE\ESTADO\estado.json", encoding="utf-8"))
        t = e["dados"]["trabalhos"].get("feitico_gerar_roteiros", {})
        return {"status": t.get("status"), "motivo": t.get("motivo")}
    except Exception as ex:
        return {"status": "desconhecido", "motivo": str(ex)[:80]}


def _gep_semear(g):
    ent, sai, sono = T._indices()
    vozes = [{"id": k, "rotulo": v.get("rotulo", k), "tipo": VA.tipo_da_voz(k, M.TTS.PERFIS)} for k, v in M.TTS.PERFIS.items()]
    return GF.semear(g, ent, sai, sono, T.nucleos(), vozes, M.FUNDOS, CAT_.carregar(M.categorias())["categorias"])


def _gep_sincronizar(item=None):
    """Melhor esforço: nunca atrapalha a geração nem a ficha. Devolve o resumo ou o erro."""
    try:
        g = GF.abrir()
        try:
            _gep_semear(g)
            if item:
                it = dict(item)
                it["_pasta_audios"] = M.AUDIOS
                GF.registrar_geracao(g, it)
            novos = GF.sincronizar(g, DI.praticas(), DI.nota_calculada)
            r = GF.resumo(g)
            r["praticas_novas"] = novos
            return r
        finally:
            g.fechar()
    except Exception as e:
        return {"erro": str(e)[:200]}


def _tijolos_api():
    ent, sai, sono = T._indices()
    P = DI.pesos()["tijolos"]
    def lista(prefixo, textos):
        out = []
        for i, t in enumerate(textos):
            id_ = "%s.%02d" % (prefixo, i)
            d = CF.estimar_duracao(t, 112, 3.0, 0, 0)["duracao_estimada_s"]
            out.append({"id": id_, "texto": t, "duracao_s": d, "n": P.get(id_, {}).get("n", 0), "peso": P.get(id_, {}).get("peso"),
                        "alertas": CF.conferir(t, exigir_saida=False)["bloqueios"] and ["bloqueio"] or []})
        return out
    nuc = []
    for n in T.nucleos():
        id_ = "tij.nucleo." + n["id"]
        nuc.append(dict(n, tij_id=id_, n_praticas=P.get(id_, {}).get("n", 0), peso=P.get(id_, {}).get("peso"),
                        duracao_s=CF.estimar_duracao(n["nucleo"], 112, 3.0, 0, 0)["duracao_estimada_s"]))
    return {"entradas": lista("tij.entrada", ent), "saidas": lista("tij.saida", sai), "sono": lista("tij.sono", sono), "nucleos": nuc}


def _montar(d):
    """Monta entrada + núcleo + saída. Marcas que o doug não preencheu ficam «ALVO»/«FRASE»/«IMAGEM» e a conferência bloqueia."""
    ent, sai, sono = T._indices()
    def pega(lista, id_):
        return lista[int(str(id_).rsplit(".", 1)[1])]
    nuc = next((n for n in T.nucleos() if n["id"] == d.get("nucleo")), None)
    if not nuc:
        return {"erro": "escolha o núcleo"}
    texto = nuc["nucleo"]
    if CASA.checar_texto(" ".join(str(d.get(c) or "") for c in ("alvo", "frase", "imagem"))):
        return {"erro": "o texto pede para dominar ou obrigar alguém. O Feitiço Guiado não gera isso."}
    for campo in ("alvo", "frase", "imagem"):
        v = (d.get(campo) or "").strip()
        if v:
            texto = texto.replace("«" + campo.upper() + "»", v)
    partes = []
    if d.get("entrada"):
        partes.append(pega(ent, d["entrada"]))
    partes.append(texto)
    if d.get("saida"):
        partes.append(pega(sono if "sono" in str(d["saida"]) else sai, d["saida"]))
    corpo = "\n\n".join(partes)
    r = CF.conferir(corpo)
    return {"texto": corpo, "tecnica": nuc["id"], "tecnica_nome": nuc["tecnica"], "fonte": nuc["fonte"], "bloqueios": r["bloqueios"], "resumo": r["resumo"]}


class H2(S.H):
    def do_GET(self):
        p = self.path.split("?")[0]
        paginas = {"/": "inicio", "/index.html": "inicio", "/inicio": "inicio", "/revisar": "revisar", "/montar": "montar", "/praticar": "praticar",
                   "/sentiu": "sentiu", "/diario": "diario", "/aprendizado": "aprendizado", "/vozes": "vozes", "/categorias": "categorias",
                   "/outra-pessoa": "casa", "/configuracoes": "configuracoes"}
        if p in paginas:
            return self._arquivo(os.path.join(AQUI, "web_v2", paginas[p] + ".html"), "text/html; charset=utf-8")
        if p.startswith("/static/"):
            nome = os.path.basename(p)
            return self._arquivo(os.path.join(AQUI, "web_v2", nome))
        if p == "/api/v2/tijolos":
            return self._json(_tijolos_api())
        if p == "/api/v2/aprendizado":
            return self._json(DI.pesos())
        if p == "/api/v2/diario":
            ps = DI.praticas()[-200:]
            for x in ps:
                x["nota"] = DI.nota_calculada(x)
            return self._json({"praticas": ps, "pesos_n": DI.pesos()["n_com_nota"]})
        if p == "/api/v2/sugerir":
            from urllib.parse import parse_qs, urlparse as _up
            q = parse_qs(_up(self.path).query)
            sono = (q.get("sono") or ["0"])[0] == "1"
            tj = _tijolos_api()
            r = {"entrada": DI.sugerir("entrada", [e["id"] for e in tj["entradas"]]),
                 "saida": DI.sugerir("sono" if sono else "saida", [e["id"] for e in (tj["sono"] if sono else tj["saidas"])])}
            return self._json(r)
        if p == "/antigo":
            return self._arquivo(os.path.join(PROG, "web", "index.html"), "text/html; charset=utf-8")
        if p == "/api/v2/estado":
            vozes = M.vozes()
            for v in vozes:
                v["hipno"] = True
            vozes.insert(0, {"id": "mistura", "rotulo": "Mistura de femininas e masculinas do HIPNO·LAB (alterna)", "neural": True, "hipno": True})
            roteiros = [os.path.basename(f) for f in AB.arquivos(M.ROTEIROS)]
            with _LK2:
                trab = sorted(TRAB2.values(), key=lambda t: t["n"], reverse=True)[:20]
            return self._json({"vozes": vozes, "fundos": M.FUNDOS, "categorias": M.categorias(), "roteiros": roteiros,
                               "trabalhos": trab, "selo": SELO, "biblioteca": M.ler_catalogo()[-30:]})
        if p.startswith("/api/v2/roteiro/"):
            nome = os.path.basename(p[len("/api/v2/roteiro/"):])
            from urllib.parse import unquote
            caminho = os.path.join(M.ROTEIROS, unquote(nome))
            if not os.path.isfile(caminho):
                return self._json({"erro": "não achei"}, 404)
            return self._json(M.ler_roteiro(caminho))
        if p == "/api/v2/gep":
            try:
                ok, erros, avisos, cont = GF.validar() if os.path.exists(GF.CAMINHO) else (None, [], [], {})
            except Exception as e:
                ok, erros, avisos, cont = False, [str(e)[:160]], [], {}
            return self._json({"arquivo": GF.CAMINHO, "existe": os.path.exists(GF.CAMINHO), "valido": ok, "erros": erros[:5], "avisos": avisos[:5], "contagens": cont})
        if p == "/api/v2/vozes":
            perfis = M.TTS.PERFIS
            rk = VA.ranking()
            out = []
            for k, v in perfis.items():
                t = VA.tipo_da_voz(k, perfis)
                out.append({"id": k, "rotulo": v.get("rotulo", k), "tipo": t, "licenca": VA.LICENCAS[t], "hipno": True, "ranking": rk.get(k)})
            return self._json({"vozes": out, "frase": VA.FRASE_PADRAO, "pronuncia": VA.ler_pronuncia(),
                               "sugeridas": ["AGLA", "YHVH", "Malkuth", "Kether", "Tiphareth", "Abramelin", "Qlipoth"]})
        if p.startswith("/api/v2/amostra/"):
            aid = p.split("/")[4]
            a = AMOSTRAS.get(aid)
            if not a:
                return self._json({"erro": "não achei"}, 404)
            if p.endswith("/audio"):
                return self._arquivo(a["arquivo"], "audio/wav") if a.get("arquivo") else self._json({"erro": "ainda não pronta"}, 409)
            return self._json({"estado": a["estado"], "erro": a["erro"], "xtts": a["xtts"]})
        if p == "/api/v2/categorias":
            return self._json(_categorias_api())
        if p == "/api/v2/config":
            return self._json({"config": CFG.ler(), "faixas": CFG.FAIXAS, "pastas": {"programa": PROG, "biblioteca": M.BIB, "dados": os.path.join(PROG, "dados"),
                               "roteiros": _ROT()}, "ficha_308": _estado_ficha(), "motor": {"xtts": bool(M.TTS.TEM_XTTS), "piper": bool(M.TTS.TEM_PIPER)},
                               "ffmpeg": bool(M._ffmpeg())})
        if p == "/api/v2/casa":
            return self._json({"modos": CASA.MODOS, "comodos": list(CASA.COMODOS), "aviso_fogo": CASA.AVISO_FOGO})
        if p == "/api/v2/exportar":
            from urllib.parse import parse_qs, urlparse as _up
            iid = (parse_qs(_up(self.path).query).get("item") or [""])[0]
            it = next((c for c in M.ler_catalogo() if c.get("id") == iid), None)
            if not it:
                return self._json({"erro": "áudio não encontrado"}, 404)
            import tempfile as _tf
            dest = os.path.join(_tf.gettempdir(), "feitico_export_" + it["id"] + os.path.splitext(it["arquivo"])[1])
            try:
                CASA.exportar_sem_metadados(os.path.join(M.AUDIOS, it["arquivo"]), dest, M._ffmpeg())
            except Exception as e:
                return self._json({"erro": str(e)}, 500)
            return self._arquivo(dest, "audio/mpeg")
        return super().do_GET()

    def do_POST(self):
        p = self.path.split("?")[0]
        if p.startswith("/api/v2/"):
            n = int(self.headers.get("Content-Length") or 0)
            try:
                dados = json.loads(self.rfile.read(n).decode("utf-8") or "{}")
            except ValueError:
                return self._json({"erro": "JSON inválido"}, 400)
            if p == "/api/v2/conferir":
                voz = dados.get("voz") or "feminina_suave"
                ids = [v["id"] for v in M.vozes()] + ["mistura"]
                r = CF.conferir(dados.get("texto") or "", vozes=ids, voz=voz, fundos=list(M.FUNDOS), fundo=dados.get("fundo") or "theta",
                                velocidade=dados.get("velocidade") or 118, pausa_entre=dados.get("pausa_entre") or 2.5)
                return self._json(r)
            if p == "/api/v2/gerar":
                dados2 = dict(dados)
                r = CF.conferir(dados2.get("texto") or "", vozes=[v["id"] for v in M.vozes()] + ["mistura"], voz=dados2.get("voz") or "feminina_suave",
                                fundos=list(M.FUNDOS), fundo=dados2.get("fundo") or "theta", velocidade=dados2.get("velocidade") or 118,
                                pausa_entre=dados2.get("pausa_entre") or 2.5)
                if not r["ok"]:
                    return self._json({"erro": "a conferência bloqueou", "bloqueios": r["bloqueios"]}, 422)
                with _LK2:
                    tid = f"v{len(TRAB2) + 1}"
                    TRAB2[tid] = {"id": tid, "n": len(TRAB2) + 1, "titulo": dados2.get("titulo") or "Sem título", "estado": "na fila",
                                  "msg": f"{FILA2.qsize()} antes deste"}
                FILA2.put((tid, dados2))
                return self._json({"ok": True, "id": tid})
            if p == "/api/v2/montar":
                return self._json(_montar(dados))
            if p == "/api/v2/pratica/iniciar":
                item = next((c for c in M.ler_catalogo() if c.get("id") == dados.get("item")), None)
                if not item:
                    return self._json({"erro": "áudio não encontrado"}, 404)
                tij = item.get("tijolos") or T.identificar(item.get("texto") or "", item.get("tecnica") or T.tecnica_do_texto(item.get("texto") or ""))
                pid = DI.iniciar(item["id"], item.get("titulo", ""), tij, item.get("categoria", ""), item.get("voz", ""), item.get("fundo", ""))
                return self._json({"ok": True, "pratica": pid, "tijolos": tij})
            if p == "/api/v2/pratica/fim":
                DI.terminar(dados.get("pratica"), dados.get("ate_o_fim"), dados.get("voltou_ao_corpo"), dados.get("posicao_frac"), dados.get("marcas"))
                if dados.get("voltou_ao_corpo"):
                    _gep_sincronizar()
                return self._json({"ok": True})
            if p == "/api/v2/ficha":
                try:
                    DI.ficha(dados.get("pratica"), dados.get("nitidez"), dados.get("momento_forte"), dados.get("emocoes"), dados.get("corpo"),
                             dados.get("incomodo"), dados.get("incomodo_texto", ""), dados.get("adormeci"), dados.get("pulou"))
                except ValueError as e:
                    return self._json({"erro": str(e)}, 400)
                _gep_sincronizar()                    # melhor esforço: o grafo aprende com a ficha, sem nunca travar a ficha
                return self._json({"ok": True})
            if p == "/api/v2/gep/sincronizar":
                return self._json(_gep_sincronizar())
            if p == "/api/v2/abrir_manual":
                m = os.path.join(r"E:\PROJETOS\Feitiço Guiado", "MANUAL_FEITICO_GUIADO.docx")
                if not os.path.exists(m):
                    m = os.path.join(PROG, "MANUAL_FEITICO_GUIADO.docx")
                if not os.path.exists(m):
                    return self._json({"erro": "o manual ainda não existe"}, 404)
                os.startfile(m)                       # ação fixa: só abre o manual ao lado do programa
                return self._json({"ok": True, "arquivo": m})
            if p == "/api/v2/ab/novo":
                ids = [k for k in M.TTS.PERFIS if not (M.TTS.PERFIS[k].get("motor") == "xtts" and not dados.get("com_xtts"))]
                par = VA.sortear_par(ids)
                frase = dados.get("frase") or VA.FRASE_PADRAO
                PARES[par["par"]] = {"A": par["A"], "B": par["B"], "frase": frase, "a": _nova_amostra(par["A"], frase), "b": _nova_amostra(par["B"], frase)}
                return self._json({"par": par["par"], "amostraA": PARES[par["par"]]["a"], "amostraB": PARES[par["par"]]["b"]})
            if p == "/api/v2/ab/voto":
                pr = PARES.get(dados.get("par"))
                if not pr:
                    return self._json({"erro": "par desconhecido"}, 404)
                try:
                    VA.registrar_voto(dados["par"], pr["A"], pr["B"], dados.get("escolha"), pr["frase"])
                except ValueError as e:
                    return self._json({"erro": str(e)}, 400)
                return self._json({"ok": True, "A": pr["A"], "B": pr["B"], "ranking": VA.ranking()})
            if p == "/api/v2/pronuncia":
                try:
                    return self._json({"ok": True, "pronuncia": VA.gravar_pronuncia(dados.get("pronuncia") or {})})
                except ValueError as e:
                    return self._json({"erro": str(e)}, 400)
            if p == "/api/v2/config":
                c, erros = CFG.gravar(dados)
                return self._json({"ok": not erros, "erros": erros, "config": c}, 200 if not erros else 400)
            if p in ("/api/v2/categorias/renomear", "/api/v2/categorias/previa", "/api/v2/categorias/mesclar", "/api/v2/categorias/desfazer", "/api/v2/categorias/padrao"):
                try:
                    CAT_.carregar(M.categorias())
                    pr_, cat_ = _ROT(), M.CATALOGO
                    if p.endswith("/renomear"):
                        CAT_.renomear(dados["id"], dados["rotulo"], pasta_roteiros=pr_, catalogo=cat_)
                    elif p.endswith("/previa"):
                        return self._json(CAT_.previa_mesclar(dados["origem"], dados["destino"], pasta_roteiros=pr_, catalogo=cat_))
                    elif p.endswith("/mesclar"):
                        CAT_.mesclar(dados["origem"], dados["destino"], pasta_roteiros=pr_, catalogo=cat_)
                    elif p.endswith("/desfazer"):
                        CAT_.desfazer(int(dados["numero"]), catalogo=cat_)
                    else:
                        CAT_.definir_padrao(dados["id"], dados.get("fundo"), dados.get("velocidade"))
                except (ValueError, KeyError) as e:
                    return self._json({"erro": str(e)}, 400)
                return self._json({"ok": True, "categorias": _categorias_api()})
            if p == "/api/v2/casa/percurso":
                try:
                    CASA.registrar("casa", None, None)
                    texto = CASA.montar_percurso(dados.get("comodos") or [], dados.get("intencao", ""))
                except PermissionError as e:
                    return self._json({"erro": str(e)}, 422)
                except ValueError as e:
                    return self._json({"erro": str(e)}, 400)
                r = CF.conferir(texto)
                return self._json({"texto": texto, "bloqueios": r["bloqueios"], "resumo": r["resumo"]})
            if p == "/api/v2/casa/consentimento":
                try:
                    return self._json({"ok": True, "registro": CASA.registrar(dados.get("modo"), dados.get("alias"), bool(dados.get("consentiu")))})
                except PermissionError as e:
                    return self._json({"erro": str(e)}, 422)
                except ValueError as e:
                    return self._json({"erro": str(e)}, 400)
            if p == "/api/v2/copia":
                import shutil as _sh
                dest = os.path.join(r"E:\PROJETOS\Feitiço Guiado\_BACKUPS\copias", time.strftime("%Y%m%d_%H%M%S"))
                if os.environ.get("FEITICO_PASTA_TESTE"):
                    dest = os.path.join(M.BIB, "copias", time.strftime("%Y%m%d_%H%M%S"))
                os.makedirs(dest, exist_ok=True)
                n = 0
                for f in (M.CATALOGO, M.CATALOGO + ".bak", DI.ARQ, CFG.ARQ, CAT_.ARQ, VA.VOTOS, VA.PRON):
                    if os.path.exists(f):
                        _sh.copy2(f, dest)
                        n += 1
                return self._json({"ok": True, "pasta": dest, "arquivos": n})
            return self._json({"erro": "caminho desconhecido"}, 404)
        return super().do_POST()


def main():
    os.makedirs(M.AUDIOS, exist_ok=True)
    threading.Thread(target=_trabalhador2, daemon=True).start()
    srv = S.ThreadingHTTPServer(("127.0.0.1", PORTA), H2)
    url = f"http://127.0.0.1:{PORTA}"
    print("Feitiço Guiado V2 aberto em", url)
    if "--sem-navegador" not in sys.argv:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    srv.serve_forever()


if __name__ == "__main__":
    main()
