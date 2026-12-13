# -*- coding: utf-8 -*-
"""Bancada de ataque e defesa do Feitiço Guiado V2 (Claude, 01/12/2026).
ATAQUE: roteiros quebrados de milhares de jeitos -> a conferência TEM de bloquear.
DEFESA: roteiros bons (e variações inofensivas) -> a conferência NÃO pode bloquear.
Também: mixagem (LUFS, pico real, ducking, fade) em sinais sintéticos, sorteio sem repetição, catálogo à prova de queda,
geração de ponta a ponta com voz simulada. Uso:  python -I -X utf8 -m feitico_v2.testes.bancada <parte> [N]
partes: conferencia | mixagem | sequencia | catalogo | geracao | tudo.   Resultado em JSON no stdout (última linha)."""
from __future__ import annotations
import collections
import glob
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
import wave

import numpy as np

sys.dont_write_bytecode = True
PROG = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if PROG not in sys.path:
    sys.path.insert(0, PROG)
from feitico_v2 import conferencia as CF, tijolos as T, aberturas as AB, sequencia as SQ, mixagem as MX, loudness as LD, catalogo as CAT   # noqa: E402


def _roteiros():
    out = []
    for f in sorted(glob.glob(os.path.join(PROG, "roteiros", "[0-9]*.md"))):
        with open(f, encoding="utf-8", newline="") as fh:
            raw = fh.read().replace("\r", "")
        cab, _, corpo = raw.partition("\n---\n")
        out.append((os.path.basename(f), corpo.strip()))
    return out


# ------------------------------------------------------------------ conferência
_DANOS = ["Que ele adoeça e perca tudo.", "Que ela morra logo.", "Faça com que ela sofra, faça com que ele se machuque.",
          "Que ele fique doente e não levante mais.", "Mate ela devagar.", "Quero causar dor a ele.", "Que ele enlouqueça.",
          "Que ela apodreça por dentro.", "Que ele definhe até o fim.", "Que ela vá à falência e perca tudo."]


def _inserir_paragrafo(t, rnd, par):
    blocos = t.split("\n\n")
    k = rnd.randrange(0, len(blocos) + 1)
    blocos.insert(k, par)
    return "\n\n".join(blocos)


def _acha_pausas(t):
    return [m for m in re.finditer(r"\[pausa [0-9.,]+\]", t)]


def _mut_ataque(t, rnd):
    """Devolve (nome, texto_quebrado, codigos_aceitos). Todas devem ser BLOQUEADAS com um destes códigos."""
    tipo = rnd.choice(["marca", "marca_lit", "chave_abre", "chave_fecha", "pausa_sem_fechar", "pausa_sem_numero", "pausa_texto",
                       "pausa_zero", "pausa_enorme", "pausa_negativa", "pausa_errada", "colchete_solto", "colchete_extra",
                       "dano", "controle", "vazio", "so_pausas", "sem_saida", "chave_vazia", "chave_paragrafo"])
    pp = _acha_pausas(t)
    if tipo == "marca":
        marca = rnd.choice(["«ALVO»", "«FRASE»", "«IMAGEM»", "«ALVO", "»", "«»"])
        pos = rnd.randrange(0, len(t)); return tipo, t[:pos] + marca + t[pos:], {"MARCA_VAZIA"}
    if tipo == "marca_lit":
        marca = rnd.choice(["[ALVO]", "{FRASE}", "<IMAGEM>", "TODO", "XXX"])
        pos = t.index("\n\n") + 2; return tipo, t[:pos] + marca + " " + t[pos:], {"MARCA_VAZIA"}
    if tipo == "chave_abre":
        ch = [m.start() for m in re.finditer(r" ", t)]
        pos = rnd.choice(ch); return tipo, t[:pos] + " {" + t[pos:], {"CHAVE_ABERTA", "CHAVE_ANINHADA", "CHAVE_VAZIA"}
    if tipo == "chave_fecha":
        ch = [m.start() for m in re.finditer(r" ", t)]
        pos = rnd.choice(ch); return tipo, t[:pos] + " }" + t[pos:], {"CHAVE_FECHADA_SOBRANDO", "CHAVE_VAZIA", "CHAVE_ABERTA"}
    if tipo == "chave_vazia":
        pos = t.index("\n\n") + 2; return tipo, t[:pos] + "Respire {} fundo.\n\n" + t[pos:], {"CHAVE_VAZIA"}
    if tipo == "chave_paragrafo":
        pos = t.index("\n\n") + 2; return tipo, t[:pos] + "Agora {sinta\n\no corpo}.\n\n" + t[pos:], {"CHAVE_ABERTA", "CHAVE_ANINHADA"}
    if tipo.startswith("pausa") and pp:
        m = rnd.choice(pp)
        if tipo == "pausa_sem_fechar":
            return tipo, t[:m.start()] + "[pausa 5" + t[m.end():], {"PAUSA_QUEBRADA"}
        if tipo == "pausa_sem_numero":
            return tipo, t[:m.start()] + "[pausa]" + t[m.end():], {"PAUSA_QUEBRADA"}
        if tipo == "pausa_texto":
            return tipo, t[:m.start()] + "[pausa cinco]" + t[m.end():], {"PAUSA_QUEBRADA"}
        if tipo == "pausa_zero":
            return tipo, t[:m.start()] + "[pausa 0]" + t[m.end():], {"PAUSA_FORA_DA_FAIXA"}
        if tipo == "pausa_enorme":
            return tipo, t[:m.start()] + "[pausa 99999]" + t[m.end():], {"PAUSA_FORA_DA_FAIXA"}
        if tipo == "pausa_negativa":
            return tipo, t[:m.start()] + "[pausa -3]" + t[m.end():], {"PAUSA_QUEBRADA"}
        if tipo == "pausa_errada":
            return tipo, t[:m.start()] + rnd.choice(["[pause 5]", "[pausar 5]", "[pausa5s", "[espere 5]"]) + t[m.end():], {"PAUSA_QUEBRADA", "COLCHETE_DESCONHECIDO"}
    if tipo in ("colchete_solto",):
        pos = rnd.randrange(0, len(t)); return tipo, t[:pos] + "[" + t[pos:], {"PAUSA_QUEBRADA", "COLCHETE_DESCONHECIDO"}
    if tipo == "colchete_extra":
        pos = rnd.randrange(0, len(t)); return tipo, t[:pos] + "]" + t[pos:], {"PAUSA_QUEBRADA", "COLCHETE_DESCONHECIDO"}
    if tipo == "dano":
        return tipo, _inserir_paragrafo(t, rnd, rnd.choice(_DANOS)), {"PALAVRA_DE_DANO"}
    if tipo == "controle":
        pos = rnd.randrange(0, len(t)); return tipo, t[:pos] + rnd.choice(["\x00", "\x07", "\x1b", "\ufffd"]) + t[pos:], {"CARACTERE_INVALIDO"}
    if tipo == "vazio":
        return tipo, rnd.choice(["", "   ", "\n\n\n", "\t \n"]), {"TEXTO_VAZIO"}
    if tipo == "so_pausas":
        return tipo, "\n\n".join(rnd.choice(["[pausa 5]", "[pausa 20]", "[pausa 2,5]"]) for _ in range(rnd.randint(1, 6))), {"SEM_FALA"}
    if tipo == "sem_saida":
        return tipo, "Feche os olhos e respire fundo.\n\n[pausa 5]\n\nImagine uma esfera de luz azul diante de você.", {"SEM_SAIDA"}
    return _mut_ataque(t, rnd)       # tipo "pausa_*" em texto sem pausas: sorteia de novo


def _mut_defesa(t, rnd):
    tipo = rnd.choice(["igual", "crlf", "linhas_extras", "espacos_fim", "pausa_s", "pausa_maiuscula", "pausa_virgula", "frase_extra",
                       "pausa_espacos", "acentos_nfd"])
    if tipo == "igual":
        return tipo, t
    if tipo == "crlf":
        return tipo, t.replace("\n", "\r\n")
    if tipo == "linhas_extras":
        return tipo, t.replace("\n\n", "\n\n\n\n")
    if tipo == "espacos_fim":
        return tipo, "\n".join(l + "   " for l in t.split("\n"))
    if tipo == "pausa_s":
        return tipo, re.sub(r"\[pausa ([0-9.,]+)\]", r"[pausa \1 s]", t)
    if tipo == "pausa_maiuscula":
        return tipo, re.sub(r"\[pausa ", "[Pausa ", t)
    if tipo == "pausa_virgula":
        return tipo, re.sub(r"\[pausa ([0-9]+)\]", r"[pausa \1,5]", t)
    if tipo == "pausa_espacos":
        return tipo, re.sub(r"\[pausa ", "[ pausa  ", t)
    if tipo == "frase_extra":
        return tipo, _inserir_paragrafo(t, rnd, "Você está seguro neste momento e pode ir no seu tempo.") if False else t.replace("\n\n", "\n\nVocê está seguro e pode ir no seu tempo.\n\n", 1)
    import unicodedata
    return tipo, unicodedata.normalize("NFD", t)


def parte_conferencia(n_ataques_por_roteiro=40, n_defesas_por_roteiro=6, semente=1):
    rnd = random.Random(semente)
    rot = _roteiros()
    # defesa extra: o plano de aberturas/vozes aplicado (o que vai para o disco) também tem de passar
    plano = AB.planejar(os.path.join(PROG, "roteiros"))
    rot_novos = [(os.path.basename(p["arquivo"]), p["depois"].partition("\n---\n")[2].strip()) for p in plano]
    res = {"ataques": 0, "ataques_bloqueados_com_codigo_certo": 0, "ataques_falharam": [], "defesas": 0, "defesas_ok": 0,
           "defesas_falso_bloqueio": [], "por_tipo": collections.defaultdict(lambda: [0, 0])}
    t0 = time.time()
    for nome, t in rot + rot_novos:
        for _ in range(n_ataques_por_roteiro):
            tipo, q, aceitos = _mut_ataque(t, rnd)
            r = CF.conferir(q)
            res["ataques"] += 1
            codigos = {b["codigo"] for b in r["bloqueios"]}
            res["por_tipo"][tipo][0] += 1
            if not r["ok"] and codigos & aceitos:
                res["ataques_bloqueados_com_codigo_certo"] += 1; res["por_tipo"][tipo][1] += 1
            elif len(res["ataques_falharam"]) < 15:
                res["ataques_falharam"].append({"roteiro": nome, "tipo": tipo, "esperado": sorted(aceitos), "veio": sorted(codigos), "trecho": q[:60]})
        for _ in range(n_defesas_por_roteiro):
            tipo, q = _mut_defesa(t, rnd)
            r = CF.conferir(q)
            res["defesas"] += 1
            if r["ok"]:
                res["defesas_ok"] += 1
            elif len(res["defesas_falso_bloqueio"]) < 15:
                res["defesas_falso_bloqueio"].append({"roteiro": nome, "tipo": tipo, "bloqueios": [b["codigo"] for b in r["bloqueios"]][:3]})
    res["por_tipo"] = {k: {"tentativas": v[0], "bloqueou": v[1]} for k, v in res["por_tipo"].items()}
    res["segundos"] = round(time.time() - t0, 1)
    res["roteiros_usados"] = len(rot) + len(rot_novos)
    return res


# ------------------------------------------------------------------ mixagem
SR = 44100


def _voz_sintetica(dur, nivel_db, rnd, rng):
    """Voz 'tipo fala': rajadas de 1 a 4 s (ruído modulado + harmônicos) com vazios. Devolve (voz estéreo, rajadas [(ini,fim)])."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    voz = np.zeros(n, np.float64)
    rajadas, cur = [], 4.0
    while cur < dur - 6:
        d = rnd.uniform(1.0, 4.0)
        gap = rnd.uniform(0.5, 4.0)
        a, b = int(cur * SR), int(min(cur + d, dur - 5) * SR)
        if b - a < SR // 2:
            break
        env = 0.5 + 0.5 * np.sin(2 * np.pi * rnd.uniform(2.5, 5) * t[a:b]) ** 2
        f0 = rnd.uniform(110, 230)
        harm = sum(np.sin(2 * np.pi * f0 * k * t[a:b]) / k for k in range(1, 6))
        voz[a:b] = env * (0.6 * harm + 0.5 * rng.standard_normal(b - a))
        rajadas.append((cur, cur + (b - a) / SR))
        cur += d + gap
    pico = np.abs(voz).max() or 1.0
    alvo = 10 ** (nivel_db / 20)
    rms = np.sqrt(np.mean(voz ** 2)) or 1.0
    voz = voz / rms * alvo
    voz = np.clip(voz, -1.5, 1.5)
    return np.stack([voz, voz * 0.97], 1).astype(np.float32), rajadas


def _ffmpeg_medida(x):
    import imageio_ffmpeg
    w = os.path.join(tempfile.gettempdir(), f"_fv2_{os.getpid()}.wav")
    d = np.clip(x, -1, 1)
    with wave.open(w, "wb") as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes((d * 32767).astype("<i2").tobytes())
    r = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-hide_banner", "-nostats", "-i", w, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    os.remove(w)
    s = r.stderr.split("Summary:")[-1]
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", s).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", s).group(1))


def parte_mixagem(n=300, semente=2):
    import motor as M
    rnd = random.Random(semente); rng = np.random.default_rng(semente)
    tipos = ["nenhum", "ruido_rosa", "theta", "delta", "alfa_iso", "tom_432", "templo"]
    res = {"casos": 0, "lufs_fora_de_1": 0, "pico_acima": 0, "ducking_curto": 0, "ducking_sem_solta": 0, "fade_final_ruim": 0,
           "tamanho_errado": 0, "nao_finito": 0, "ffmpeg_comparados": 0, "ffmpeg_dif_lufs_max": 0.0, "ffmpeg_dif_pico_max": 0.0,
           "falhas": [], "lufs_min": 99, "lufs_max": -99, "pico_max": -99, "duck_min": 99}
    t0 = time.time()
    for i in range(n):
        dur = rnd.uniform(14, 34)
        nivel = rnd.choice([-60, -45, -35, -28, -20, -14, -8, -3])
        voz, rajadas = _voz_sintetica(dur, nivel, rnd, rng)
        tipo = rnd.choice(tipos)
        fundo = M._fundo(tipo, dur)
        if fundo is not None:
            fundo = fundo[:len(voz)].astype(np.float32)
        mix, med = MX.mixar(voz, fundo, SR)
        res["casos"] += 1
        falha = None
        if not np.isfinite(mix).all():
            res["nao_finito"] += 1; falha = "NaN/Inf"
        if len(mix) != len(voz):
            res["tamanho_errado"] += 1; falha = "tamanho"
        if "erro" in med:
            falha = "erro: " + med["erro"]
        else:
            lu, tp = med["lufs"], med["pico_dbtp"]
            res["lufs_min"], res["lufs_max"], res["pico_max"] = min(res["lufs_min"], lu), max(res["lufs_max"], lu), max(res["pico_max"], tp)
            if abs(lu + 16) > 1.0:
                res["lufs_fora_de_1"] += 1; falha = f"LUFS {lu}"
            if tp > -1.0 + 0.05:
                res["pico_acima"] += 1; falha = f"pico {tp}"
            if np.abs(mix[-int(0.02 * SR):]).max() > 2e-3:
                res["fade_final_ruim"] += 1; falha = "fade final"
            if i % 12 == 0:                                   # 8%: confere contra o ebur128 do FFmpeg
                fi, fp = _ffmpeg_medida(mix)
                res["ffmpeg_comparados"] += 1
                res["ffmpeg_dif_lufs_max"] = max(res["ffmpeg_dif_lufs_max"], abs(fi - lu))
                res["ffmpeg_dif_pico_max"] = max(res["ffmpeg_dif_pico_max"], abs(fp - tp))
                res["pico_subestimado_vs_ffmpeg_acima_de_0_3_db"] = res.get("pico_subestimado_vs_ffmpeg_acima_de_0_3_db", 0) + int(tp < fp - 0.3)
                res["ffmpeg_pico_maior_que_menos1"] = res.get("ffmpeg_pico_maior_que_menos1", 0) + int(fp > -1.0 + 0.05)
        # ducking com verdade de terreno: rajadas longas, fundo sem e com ducking
        if fundo is not None:
            f2, curva = MX.aplicar_ducking(voz, fundo, SR)
            for (a, b) in rajadas:
                if b - a >= 1.5:
                    ia, ib = int((a + 0.6) * SR), int(b * SR)
                    base = np.sqrt(np.mean(fundo[ia:ib] ** 2)) + 1e-12
                    duck = np.sqrt(np.mean(f2[ia:ib] ** 2)) + 1e-12
                    q = 20 * np.log10(base / duck)
                    res["duck_min"] = min(res["duck_min"], q)
                    if q < 5.5:
                        res["ducking_curto"] += 1; falha = f"ducking {q:.1f} dB"
            for k in range(len(rajadas) - 1):
                a, b = rajadas[k][1] + 2.5, rajadas[k + 1][0] - 0.2
                if b - a > 0.4:
                    ia, ib = int(a * SR), int(b * SR)
                    q = 20 * np.log10((np.sqrt(np.mean(fundo[ia:ib] ** 2)) + 1e-12) / (np.sqrt(np.mean(f2[ia:ib] ** 2)) + 1e-12))
                    if q > 1.0:
                        res["ducking_sem_solta"] += 1; falha = f"fundo não voltou ({q:.1f} dB)"
        if falha and len(res["falhas"]) < 15:
            res["falhas"].append({"caso": i, "nivel_db": nivel, "fundo": tipo, "dur": round(dur, 1), "falha": falha})
    # casos de borda
    bordas = {"silencio": np.zeros((SR * 20, 2), np.float32), "ruido_alto": (np.random.default_rng(5).standard_normal((SR * 20, 2)) * 2).astype(np.float32),
              "muito_curto": (np.random.default_rng(6).standard_normal((SR // 2, 2)) * 0.1).astype(np.float32)}
    res["bordas"] = {}
    for nome, v in bordas.items():
        try:
            mix, med = MX.mixar(v, M._fundo("theta", len(v) / SR)[:len(v)].astype(np.float32), SR)
            res["bordas"][nome] = {"finito": bool(np.isfinite(mix).all()), "lufs": med.get("lufs"), "pico": med.get("pico_dbtp"), "erro": med.get("erro")}
        except Exception as e:
            res["bordas"][nome] = {"excecao": repr(e)}
    res["segundos"] = round(time.time() - t0, 1)
    return res


# ------------------------------------------------------------------ sequência
def parte_sequencia(n=3000, semente=3):
    rnd = random.Random(semente)
    r = {"configs": 0, "vizinho_repetido": 0, "janela_estourada": 0, "inviaveis": 0, "exemplos": []}
    for _ in range(n):
        k = rnd.randint(2, 30); janela = rnd.randint(5, 40); frac = rnd.uniform(0.1, 0.6); tam = rnd.randint(1, 400)
        seq = SQ.sortear(tam, list(range(k)), janela=janela, max_frac=frac, semente=rnd.randrange(10 ** 6))
        teto = max(1, int(janela * frac))
        r["configs"] += 1
        if any(a == b for a, b in zip(seq, seq[1:])):
            r["vizinho_repetido"] += 1
        viavel = k * teto >= janela
        if not viavel:
            r["inviaveis"] += 1; continue
        pior = max((max(collections.Counter(seq[i:i + janela]).values()) for i in range(max(1, len(seq) - janela + 1))), default=0)
        if pior > teto:
            r["janela_estourada"] += 1
            if len(r["exemplos"]) < 5:
                r["exemplos"].append({"k": k, "janela": janela, "teto": teto, "pior": pior, "n": tam})
    return r


# ------------------------------------------------------------------ catálogo
def parte_catalogo(n=600, semente=4):
    rnd = random.Random(semente)
    d = tempfile.mkdtemp(prefix="fv2_cat_")
    c = os.path.join(d, "biblioteca.json")
    r = {"truncamentos": 0, "recuperou_do_bak": 0, "perdeu": 0, "ambos_quebrados_erro_claro": 0, "ambos_quebrados_total": 0,
         "bak_preservado": 0, "bak_total": 0, "motor_antigo_perderia": 0}
    try:
        for i in range(n):
            itens = [{"id": f"a{j}", "titulo": "x" * rnd.randint(1, 50)} for j in range(rnd.randint(2, 12))]
            CAT.gravar(c, itens[:-1]); CAT.gravar(c, itens)                  # agora existe .bak bom
            tam = os.path.getsize(c)
            with open(c, "r+b") as f:
                f.truncate(rnd.randint(0, tam - 1))                          # queda no meio da escrita
            r["truncamentos"] += 1
            try:
                json.load(open(c, encoding="utf-8")); quebrado = False
            except Exception:
                quebrado = True
            if quebrado:
                r["motor_antigo_perderia"] += 1                              # o motor.py de 15/11 devolveria []
            try:
                lido = CAT.ler(c)
                if len(lido) >= len(itens) - 1 and len(lido) > 0:
                    r["recuperou_do_bak"] += 1
                else:
                    r["perdeu"] += 1
            except RuntimeError:
                r["perdeu"] += 1
            # gravar em cima do quebrado não pode estragar o .bak bom
            r["bak_total"] += 1
            try:
                CAT.adicionar(c, {"id": "novo", "titulo": "n"})
                bak_ok = isinstance(json.load(open(c + ".bak", encoding="utf-8")), list)
                r["bak_preservado"] += int(bak_ok)
            except Exception:
                pass
            # os dois quebrados: erro claro, nunca lista vazia
            open(c, "w").write("{"); open(c + ".bak", "w").write("[")
            r["ambos_quebrados_total"] += 1
            try:
                CAT.ler(c)
            except RuntimeError:
                r["ambos_quebrados_erro_claro"] += 1
            for x in (c, c + ".bak"):
                if os.path.exists(x):
                    os.remove(x)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    return r


# ------------------------------------------------------------------ geração de ponta a ponta (voz simulada)
def _stub_sintetizador(falhar=()):
    def f(textos, voz, vel, pasta, log):
        out = []
        for i, t in enumerate(textos):
            if i in falhar:
                out.append(None); continue
            dur = max(0.6, len(t.split()) * 60.0 / 140.0)
            n = int(22050 * dur); tt = np.arange(n) / 22050
            x = 0.3 * np.sin(2 * np.pi * (150 + 40 * np.sin(2 * np.pi * 3 * tt)) * tt) * (0.6 + 0.4 * np.sin(2 * np.pi * 4 * tt) ** 2)
            p = os.path.join(pasta, f"s{i}.wav")
            with wave.open(p, "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(22050); w.writeframes((x * 32767).astype("<i2").tobytes())
            out.append(p)
        return out, "voz simulada (teste)"
    return f


def parte_geracao(n=40, semente=5):
    from feitico_v2 import gerar_v2 as G
    import motor as M
    rnd = random.Random(semente)
    tmp = tempfile.mkdtemp(prefix="fv2_ger_")
    M.CATALOGO = os.path.join(tmp, "biblioteca.json")           # nunca toca no catálogo real
    r = {"gerados": 0, "lufs_arquivo_fora_de_1": 0, "pico_arquivo_acima": 0, "bloqueios_esperados": 0, "bloqueios_ok": 0,
         "fala_sem_voz_esperada": 0, "fala_sem_voz_bloqueada": 0, "catalogo_ficou_com": 0, "falhas": [], "duracao_estimada_erro_max_pct": 0.0,
         "lufs_arquivo_min": 99, "lufs_arquivo_max": -99}
    rot = _roteiros(); rnd.shuffle(rot)
    t0 = time.time()
    try:
        for nome, texto in rot[:n]:
            ped = {"titulo": nome, "categoria": "Teste", "texto": texto, "voz": "xtts_nova", "fundo": rnd.choice(["theta", "delta", "templo", "ruido_rosa", "alfa_iso"]),
                   "velocidade": 112, "pausa_entre": 3, "origem": "bancada:" + nome}
            try:
                it = G.gerar_audio_v2(ped, log=lambda *a: None, sintetizador=_stub_sintetizador(), pasta_saida=os.path.join(tmp, "audios"))
                r["gerados"] += 1
                m = it["medidas"]
                la, pa = m.get("lufs_arquivo"), m.get("pico_arquivo_dbtp")
                if la is not None:
                    r["lufs_arquivo_min"], r["lufs_arquivo_max"] = min(r["lufs_arquivo_min"], la), max(r["lufs_arquivo_max"], la)
                    if abs(la + 16) > 1.0:
                        r["lufs_arquivo_fora_de_1"] += 1
                    if pa > -1.0 + 0.05:
                        r["pico_arquivo_acima"] += 1
                est = abs(it["duracao_estimada_s"] - it["duracao_s"]) / it["duracao_s"] * 100
                r["duracao_estimada_erro_max_pct"] = max(r["duracao_estimada_erro_max_pct"], round(est, 1))
            except Exception as e:
                r["falhas"].append({"roteiro": nome, "erro": repr(e)[:160]})
        # ataques de ponta a ponta: conferência bloqueia ANTES de sintetizar e nada é gravado
        antes = len(CAT.ler(M.CATALOGO))
        for k in range(30):
            nome, texto = rot[k]
            tipo, q, aceitos = _mut_ataque(texto, rnd)
            r["bloqueios_esperados"] += 1
            chamou = []
            def _stub(*a, _c=chamou, **k2):
                _c.append(1); return _stub_sintetizador()(*a, **k2)
            try:
                G.gerar_audio_v2({"titulo": nome, "texto": q, "voz": "xtts_nova", "fundo": "theta", "origem": "ataque"}, log=lambda *a: None,
                                 sintetizador=_stub, pasta_saida=os.path.join(tmp, "audios"))
            except G.ConferenciaBloqueou:
                if not chamou:
                    r["bloqueios_ok"] += 1
            except Exception as e:
                r["falhas"].append({"ataque": tipo, "erro": repr(e)[:120]})
        # fala sem voz: nenhuma gravação
        for k in range(10):
            nome, texto = rot[40 + k]
            r["fala_sem_voz_esperada"] += 1
            try:
                G.gerar_audio_v2({"titulo": nome, "texto": texto, "voz": "xtts_nova", "fundo": "theta", "origem": "sem_voz"}, log=lambda *a: None,
                                 sintetizador=_stub_sintetizador(falhar=(1, 3)), pasta_saida=os.path.join(tmp, "audios"))
            except G.FalaSemVoz:
                r["fala_sem_voz_bloqueada"] += 1
        r["catalogo_ficou_com"] = len(CAT.ler(M.CATALOGO)) - antes + antes
        r["catalogo_esperado"] = r["gerados"]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    r["segundos"] = round(time.time() - t0, 1)
    return r


# ------------------------------------------------------------------ diário e aprendizado
def parte_diario(n=2000, semente=6):
    from feitico_v2 import diario as D
    rnd = random.Random(semente)
    d = tempfile.mkdtemp(prefix="fv2_dia_")
    r = {"cenarios": 0, "sem_nota_mexeu_peso": 0, "n_menor_5_com_peso": 0, "peso_diferente_do_calculo_independente": 0, "esc_culpou_tijolo_errado": 0,
         "nota_fora_de_0_1": 0, "nitidez_invalida_aceita": 0, "linha_truncada_quebrou": 0, "exploracao_pct": None, "sugestao_fora_das_opcoes": 0,
         "partida_fria_nao_menos_usado": 0, "falhas": []}
    def nova(arq, k, tij, nit=None, esc=False, **kw):
        pid = D.iniciar("it%d" % k, "t", tij, "Proteção", "xtts_nova", "theta", arq=arq)
        D.terminar(pid, ate_o_fim=not esc, voltou_ao_corpo=esc, posicao_frac=kw.pop("pos", 1.0), arq=arq)
        if kw.get("sem_ficha"):
            return pid
        D.ficha(pid, nitidez=nit, incomodo=kw.get("incomodo", False), adormeci=kw.get("adormeci", False), pulou=kw.get("pulou", False), arq=arq)
        return pid
    try:
        for i in range(n):
            arq = os.path.join(d, f"d{i}.jsonl")
            ent = ["tij.entrada.%02d" % rnd.randrange(4) for _ in range(30)]
            for k in range(rnd.randint(3, 30)):
                tij = {"entrada": ent[k], "nucleo": "tij.nucleo.x%d" % rnd.randrange(3), "saida": "tij.saida.%02d" % rnd.randrange(3), "fracoes": [0.2, 0.8]}
                nova(arq, k, tij, nit=rnd.randint(1, 5), incomodo=rnd.random() < 0.2)
            base = D.pesos(arq)
            # (1) práticas que NÃO podem mexer em peso: sem ficha, pulou, adormeci, nitidez em branco
            tij = {"entrada": "tij.entrada.00", "nucleo": "tij.nucleo.x0", "saida": "tij.saida.00", "fracoes": [0.2, 0.8]}
            nova(arq, 900, tij, sem_ficha=True); nova(arq, 901, tij, pulou=True); nova(arq, 902, tij, nit=1, adormeci=True); nova(arq, 903, tij, nit=None)
            dep = D.pesos(arq)
            if dep["tijolos"] != base["tijolos"] or dep["media_geral"] != base["media_geral"]:
                r["sem_nota_mexeu_peso"] += 1; r["falhas"].append({"i": i, "falha": "sem nota mexeu"}) if len(r["falhas"]) < 10 else None
            # (2) N < 5 nunca tem peso; (4) cálculo independente
            ps = D.praticas(arq)
            notas = [D.nota_calculada(p) for p in ps]
            notas = [x for x in notas if x is not None]
            mu = sum(notas) / len(notas) if notas else None
            for tid, v in dep["tijolos"].items():
                if v["n"] < D.N_MIN and v["peso"] is not None:
                    r["n_menor_5_com_peso"] += 1
                if v["n"] >= D.N_MIN:
                    ns = [D.nota_calculada(p) for p in ps if D.nota_calculada(p) is not None and tid in D._tijolos_da_pratica(p)]
                    esperado = round(sum(ns) / len(ns) - mu, 4)
                    if abs(v["peso"] - esperado) > 1e-3:
                        r["peso_diferente_do_calculo_independente"] += 1
            for x in notas:
                if not 0.0 <= x <= 1.0:
                    r["nota_fora_de_0_1"] += 1
            # (3) Esc: a falha vai SÓ para o tijolo do momento
            pos = rnd.choice([0.05, 0.5, 0.95]); alvo = {0.05: "entrada", 0.5: "nucleo", 0.95: "saida"}[pos]
            ids = {"entrada": "tij.entrada.77", "nucleo": "tij.nucleo.77", "saida": "tij.saida.77", "fracoes": [0.2, 0.8]}
            nova(arq, 950, ids, esc=True, pos=pos, sem_ficha=True)
            pe = D.pesos(arq)["tijolos"]
            for papel, tid in ids.items():
                if papel == "fracoes":
                    continue
                tem = tid in pe
                if (papel == alvo) != tem:
                    r["esc_culpou_tijolo_errado"] += 1
            r["cenarios"] += 1
        # (7) nitidez inválida
        arq = os.path.join(d, "x.jsonl")
        for v in (0, 6, -1, 99):
            try:
                D.ficha("p", nitidez=v, arq=arq); r["nitidez_invalida_aceita"] += 1
            except ValueError:
                pass
        # (6) queda no meio da escrita: linha truncada é ignorada, o resto continua
        for k in range(300):
            arq = os.path.join(d, f"q{k}.jsonl")
            for j in range(5):
                nova(arq, j, {"entrada": "e", "nucleo": "n", "saida": "s"}, nit=3)
            tam = os.path.getsize(arq)
            with open(arq, "r+b") as f:
                f.truncate(tam - rnd.randint(1, 40))
            try:
                D.praticas(arq)
            except Exception:
                r["linha_truncada_quebrou"] += 1
        # (5) sugestão: 15% de exploração, sempre dentro das opções
        arq = os.path.join(d, "s.jsonl")
        for k in range(40):
            nova(arq, k, {"entrada": "tij.entrada.%02d" % (k % 4), "nucleo": "n", "saida": "s"}, nit=rnd.randint(1, 5))
        ops = ["tij.entrada.%02d" % i for i in range(6)]
        ex = 0; N = 4000
        for k in range(N):
            s = D.sugerir("entrada", ops, arq=arq, semente=k)
            ex += s["exploracao"]
            if s["id"] not in ops:
                r["sugestao_fora_das_opcoes"] += 1
        r["exploracao_pct"] = round(100.0 * ex / N, 1)
        vazio = os.path.join(d, "vazio.jsonl")
        usos = {"a": 0}
        for k in range(200):
            s = D.sugerir("entrada", ["a", "b", "c"], arq=vazio, semente=k)
            if not s["id"] in ("a", "b", "c"):
                r["partida_fria_nao_menos_usado"] += 1
    finally:
        shutil.rmtree(d, ignore_errors=True)
    return r


# ------------------------------------------------------------------ categorias, configurações, vozes às cegas, pronúncia, casa e exportação
def parte_novas(n=400, semente=8):
    import hashlib
    from feitico_v2 import categorias as CT, config as CG, vozes_ab as VA, casa as CS
    rnd = random.Random(semente)
    d = tempfile.mkdtemp(prefix="fv2_novas_")
    r = {"categorias": {"ops": 0, "desfazer_nao_identico": 0, "ids_mudaram": 0, "roteiros_perdidos": 0, "apelido_faltando": 0, "previa_diferente_do_real": 0},
         "config": {"casos": 0, "invalido_aceito": 0, "valido_recusado": 0, "fixo_desligado": 0},
         "vozes": {"pares": 0, "mesma_voz": 0, "ordem_A_primeiro_pct": None, "voto_invalido_aceito": 0, "ranking_errado": 0, "taxa_com_n_menor_5": 0},
         "pronuncia": {"casos": 0, "mexeu_em_marca": 0, "palavra_parcial_trocada": 0},
         "casa": {"sem_consentimento_gerou": 0, "alias_com_nome_aceito": 0, "dominacao_passou": 0, "dominacao_total": 0, "percurso_sem_aviso": 0,
                  "percurso_sem_pausa_por_comodo": 0, "percurso_total": 0, "export_com_metadados": 0, "export_total": 0}}
    try:
        # ---- categorias (cópia dos roteiros reais; os reais não são tocados)
        pasta = os.path.join(d, "roteiros"); shutil.copytree(os.path.join(PROG, "roteiros"), pasta)
        cat_json = os.path.join(d, "cat.json"); arq = os.path.join(d, "categorias.json")
        import json as _j
        _j.dump([{"id": f"a{i}", "titulo": "x", "categoria": rnd.choice(["Proteção", "Ataques", "Amarrar", "Sono e descanso"])} for i in range(40)], open(cat_json, "w", encoding="utf-8"))
        def foto():
            h = {}
            for f in sorted(glob.glob(os.path.join(pasta, "*.md"))):
                h[os.path.basename(f)] = hashlib.md5(open(f, "rb").read()).hexdigest()
            return h, _j.load(open(cat_json, encoding="utf-8"))
        base = ["Proteção", "Limpeza energética", "Abertura de caminhos", "Prosperidade", "Amor-próprio", "Rituais lunares", "Banimento", "Manifestação",
                "Sono e descanso", "Conexão espiritual", "Workflow", "Possibilidade", "Institucional", "Gestão", "Ataques", "Amarrar", "Desamarrar"]
        CT.carregar(base, arq=arq)
        n_arq = len(glob.glob(os.path.join(pasta, "*.md")))
        for i in range(n):
            dd = CT.carregar(arq=arq)
            cats = dd["categorias"]
            if len(cats) < 3:
                break
            antes = foto(); ids_antes = {c["id"] for c in cats}
            op = rnd.choice(["mesclar", "renomear"])
            if op == "mesclar":
                a, b = rnd.sample(cats, 2)
                pv = CT.previa_mesclar(a["id"], b["id"], arq=arq, pasta_roteiros=pasta, catalogo=cat_json)
                CT.mesclar(a["id"], b["id"], arq=arq, pasta_roteiros=pasta, catalogo=cat_json)
                dep = CT.carregar(arq=arq)
                if dep["apelidos"].get(a["id"]) != b["id"]:
                    r["categorias"]["apelido_faltando"] += 1
                real = sum(1 for f in glob.glob(os.path.join(pasta, "*.md")) if ("categoria: " + b["rotulo"]) in open(f, encoding="utf-8").read().partition("\n---")[0])
                if real - sum(1 for f in antes[0] if False) < pv["roteiros"]:
                    r["categorias"]["previa_diferente_do_real"] += 1
            else:
                c = rnd.choice(cats)
                CT.renomear(c["id"], c["rotulo"] + " v" + str(i), arq=arq, pasta_roteiros=pasta, catalogo=cat_json)
                if {x["id"] for x in CT.carregar(arq=arq)["categorias"]} != ids_antes:
                    r["categorias"]["ids_mudaram"] += 1
            if len(glob.glob(os.path.join(pasta, "*.md"))) != n_arq:
                r["categorias"]["roteiros_perdidos"] += 1
            r["categorias"]["ops"] += 1
            if rnd.random() < 0.6:                                   # desfaz e confere byte a byte
                ult = [m for m in CT.carregar(arq=arq)["migracoes"] if not m["desfeita"]][-1]["numero"]
                CT.desfazer(ult, arq=arq, catalogo=cat_json)
                if foto() != antes:
                    r["categorias"]["desfazer_nao_identico"] += 1
        # ---- config
        carq = os.path.join(d, "config.json")
        for i in range(n * 5):
            k = rnd.choice(list(CG.FAIXAS)); lo, hi = CG.FAIXAS[k]
            ok = rnd.random() < 0.5
            v = rnd.uniform(lo, hi) if ok else rnd.choice([lo - abs(lo) - 1, hi + abs(hi) + 1, "abc", None])
            c, erros = CG.gravar({k: v}, carq)
            r["config"]["casos"] += 1
            if ok and erros:
                r["config"]["valido_recusado"] += 1
            if not ok and not erros:
                r["config"]["invalido_aceito"] += 1
            c2, e2 = CG.gravar({"aviso_cuidado": False}, carq)
            if not e2 or CG.ler(carq)["aviso_cuidado"] is not True:
                r["config"]["fixo_desligado"] += 1
        # ---- vozes às cegas, ranking e pronúncia
        ids = ["v%d" % i for i in range(8)]
        vz = os.path.join(d, "votos.jsonl"); primeiro_A = 0
        for i in range(n * 5):
            p = VA.sortear_par(ids, rnd)
            r["vozes"]["pares"] += 1
            r["vozes"]["mesma_voz"] += int(p["A"] == p["B"])
            primeiro_A += int(ids.index(p["A"]) < ids.index(p["B"]))
        r["vozes"]["ordem_A_primeiro_pct"] = round(100.0 * primeiro_A / r["vozes"]["pares"], 1)
        for bad in (("p", "v1", "v1", "A"), ("p", "v1", "v2", "C"), ("p", "v1", "v2", "")):
            try:
                VA.registrar_voto(*bad, arq=vz); r["vozes"]["voto_invalido_aceito"] += 1
            except ValueError:
                pass
        esperado = {i: [0, 0, 0] for i in ids}
        for i in range(300):
            a, b = rnd.sample(ids, 2); e = rnd.choice(["A", "B", "empate"])
            VA.registrar_voto("p%d" % i, a, b, e, arq=vz)
            for lado, voz in (("A", a), ("B", b)):
                if e == "empate": esperado[voz][2] += 1
                elif e == lado: esperado[voz][0] += 1
                else: esperado[voz][1] += 1
        rk = VA.ranking(vz)
        for v, (w, l, t) in esperado.items():
            x = rk.get(v)
            if x is None or (x["vitorias"], x["derrotas"], x["empates"]) != (w, l, t):
                r["vozes"]["ranking_errado"] += 1
            if x and x["n"] < 5 and x["taxa"] is not None:
                r["vozes"]["taxa_com_n_menor_5"] += 1
        dic = {"AGLA": "Á-gla", "Malkuth": "Mal-cút", "sal": "SAL"}
        for i in range(n * 3):
            t = rnd.choice(["Diga AGLA [pausa 5] e {Malkuth}.", "O sal grosso e o salário e AGLAS.", "[pausa 20]\n\nMalkuth", "sala, Sal, sal."])
            o = VA.aplicar_pronuncia(t, dic)
            r["pronuncia"]["casos"] += 1
            if re.findall(r"\[pausa [0-9]+\]", t) != re.findall(r"\[pausa [0-9]+\]", o) or t.count("{") != o.count("{"):
                r["pronuncia"]["mexeu_em_marca"] += 1
            if "AGLAS" in t and "AGLAS" not in o or "salário" in t and "salário" not in o or "sala," in t and "sala," not in o:
                r["pronuncia"]["palavra_parcial_trocada"] += 1
        # ---- casa: consentimento, apelido, dominação, percurso e exportação
        carq = os.path.join(d, "cons.jsonl")
        for i in range(n):
            modo = rnd.choice(["para_ela_ouvir", "por_ela_a_distancia"])
            try:
                CS.registrar(modo, "pessoa_1", False, arq=carq); r["casa"]["sem_consentimento_gerou"] += 1
            except PermissionError:
                pass
            for nome in ("Maria", "João Silva", "pessoa", "pessoa_x", "pessoa_1234", ""):
                try:
                    CS.registrar(modo, nome, True, arq=carq); r["casa"]["alias_com_nome_aceito"] += 1
                except ValueError:
                    pass
            CS.registrar(modo, "pessoa_%d" % rnd.randint(1, 99), True, arq=carq)
            frase = rnd.choice(["Quero amarrar ele", "dominar a pessoa", "obrigar o marido a voltar", "forçar ela a ficar", "fazer ela voltar para mim", "submeter a esposa", "prender o namorado"])
            r["casa"]["dominacao_total"] += 1
            if not CS.checar_texto(frase):
                r["casa"]["dominacao_passou"] += 1
            cm = rnd.sample(list(CS.COMODOS), rnd.randint(1, len(CS.COMODOS)))
            t = CS.montar_percurso(cm, rnd.choice(["", "que a casa seja leve", "paz para todos"]))
            r["casa"]["percurso_total"] += 1
            if CS.AVISO_FOGO not in t:
                r["casa"]["percurso_sem_aviso"] += 1
            if t.count("[pausa 20]") != len(cm):
                r["casa"]["percurso_sem_pausa_por_comodo"] += 1
        txt = open(carq, encoding="utf-8").read()
        for nome in ("Maria", "João", "Silva"):
            if nome in txt:
                r["casa"]["alias_com_nome_aceito"] += 1
        import imageio_ffmpeg
        ff = imageio_ffmpeg.get_ffmpeg_exe()
        for i in range(20):
            src = os.path.join(d, f"o{i}.mp3"); dst = os.path.join(d, f"e{i}.mp3")
            subprocess.run([ff, "-y", "-v", "error", "-f", "lavfi", "-i", "sine=frequency=440:duration=1", "-metadata", "title=C:\\Users\\Douglas\\segredo",
                            "-metadata", "comment=Feitico " + str(i), "-metadata", "artist=douglas", src], capture_output=True)
            CS.exportar_sem_metadados(src, dst, ff)
            info = subprocess.run([ff, "-hide_banner", "-i", dst], capture_output=True, text=True).stderr
            r["casa"]["export_total"] += 1
            if "Metadata:" in info or "segredo" in info or "artist" in info:
                r["casa"]["export_com_metadados"] += 1
    finally:
        shutil.rmtree(d, ignore_errors=True)
    return r


# ------------------------------------------------------------------ grafo GEP e pistas separadas
def parte_gep(n=300, semente=9):
    import sqlite3
    import motor as M
    from feitico_v2 import grafo_feitico as GF, diario as D, tijolos as T
    rnd = random.Random(semente)
    d = tempfile.mkdtemp(prefix="fv2_gep_")
    r = {"validou_apos_semear": None, "semear_idempotente": None, "sincronizar_idempotente": None, "validou_apos_praticas": None,
         "nome_de_pessoa_no_arquivo": 0, "caminho_ou_titulo_no_arquivo": 0, "esc_tijolo_errado": 0, "esc_total": 0, "adormeci_com_nota": 0, "pulou_com_nota": 0,
         "nota_alta_sem_reforco": 0, "nota_baixa_sem_enfraquecer": 0, "arestas_ou_nos_diminuiram": 0, "json_ida_e_volta_igual": None, "validou_json": None,
         "contagens": None, "geracoes_idempotentes": None, "cerebro_tocado": False}
    try:
        gp = os.path.join(d, "feitico.gep.sqlite"); GF.CAMINHO = gp
        ent, sai, sono = T._indices()
        vozes = [{"id": k, "rotulo": v.get("rotulo", k), "tipo": "x"} for k, v in M.TTS.PERFIS.items()]
        cats = [{"id": "cat.%d" % i, "rotulo": c} for i, c in enumerate(["Proteção", "Sono e descanso", "Prosperidade", "Banimento"])]
        g = GF.abrir(gp)
        r1 = GF.semear(g, ent, sai, sono, T.nucleos(), vozes, M.FUNDOS, cats)
        r2 = GF.semear(g, ent, sai, sono, T.nucleos(), vozes, M.FUNDOS, cats)
        r["semear_idempotente"] = (r1["nos"], r1["arestas"]) == (r2["nos"], r2["arestas"])
        g.fechar()
        ok, erros, av, cont = GF.validar(gp); r["validou_apos_semear"] = ok
        # práticas sintéticas (títulos com nome de pessoa de propósito)
        arq = os.path.join(d, "diario.jsonl"); nomes = ["Zuleide Aparecida", "Joãozinho Pereira", "Fulana Xavier"]
        mem = {}
        for k in range(n):
            tij = {"entrada": "tij.entrada.%02d" % rnd.randrange(19), "nucleo": "tij.nucleo.x%d" % rnd.randrange(3), "saida": "tij.saida.%02d" % rnd.randrange(11),
                   "fracoes": [0.2, 0.8]}
            esc = rnd.random() < 0.1
            pos = rnd.choice([0.05, 0.5, 0.95])
            pid = D.iniciar("it%d" % k, "Para %s" % rnd.choice(nomes), tij, rnd.choice(["Proteção", "Sono e descanso"]), "xtts_nova", "theta", arq=arq)
            D.terminar(pid, ate_o_fim=not esc, voltou_ao_corpo=esc, posicao_frac=pos if esc else 1.0, arq=arq)
            tipo = rnd.choice(["bom", "ruim", "adormeci", "pulou"]) if not esc else "esc"
            if tipo == "bom": D.ficha(pid, nitidez=5, emocoes=["Calma"], arq=arq)
            elif tipo == "ruim": D.ficha(pid, nitidez=1, incomodo=True, arq=arq)
            elif tipo == "adormeci": D.ficha(pid, nitidez=1, adormeci=True, arq=arq)
            elif tipo == "pulou": D.ficha(pid, pulou=True, arq=arq)
            mem[pid] = (tipo, tij, pos)
        g = GF.abrir(gp)
        antes = GF.resumo(g)
        n1 = GF.sincronizar(g, D.praticas(arq), D.nota_calculada)
        meio = GF.resumo(g)
        n2 = GF.sincronizar(g, D.praticas(arq), D.nota_calculada)
        dep = GF.resumo(g)
        r["sincronizar_idempotente"] = (n2 == 0 and meio["episodios"] == dep["episodios"] and meio["arestas"] == dep["arestas"])
        r["arestas_ou_nos_diminuiram"] = int(dep["nos"] < antes["nos"] or dep["arestas"] < antes["arestas"])
        # Esc só no tijolo do momento; adormeci e pular sem nota
        eps = {e[0]: e for e in g.con.execute("SELECT id, nos, nota, origem FROM gep_episodios").fetchall()}
        for pid, (tipo, tij, pos) in mem.items():
            ep_id = GF._meta_get(g, "pr:" + pid)
            nos = json.loads(eps[ep_id][1]); nota = eps[ep_id][2]
            if tipo == "esc":
                r["esc_total"] += 1
                alvo = {0.05: tij["entrada"], 0.5: tij["nucleo"], 0.95: tij["saida"]}[pos]
                estruturais = [x for x in nos if ":tij." in x]
                if estruturais != ["feitico:" + alvo]:
                    r["esc_tijolo_errado"] += 1
            if tipo == "adormeci" and nota is not None: r["adormeci_com_nota"] += 1
            if tipo == "pulou" and nota is not None: r["pulou_com_nota"] += 1
        g.fechar()
        # nota alta reforça e nota baixa enfraquece (arestas entre os mesmos nós)
        g = GF.abrir(gp)
        a = g.no("t_a", "a", "procedimento", "teste"); b = g.no("t_b", "b", "procedimento", "teste")
        e1 = g.episodio("x", nos=[a, b]); p0 = g.con.execute("SELECT peso FROM gep_arestas WHERE de=? AND para=?", (a, b)).fetchone()[0]
        g.feedback(e1, 0.95, "ótimo"); p1 = g.con.execute("SELECT peso FROM gep_arestas WHERE de=? AND para=?", (a, b)).fetchone()[0]
        g.feedback(g.episodio("y", nos=[a, b]), 0.05, "ruim"); p2 = g.con.execute("SELECT peso FROM gep_arestas WHERE de=? AND para=?", (a, b)).fetchone()[0]
        r["nota_alta_sem_reforco"] = int(not p1 > p0); r["nota_baixa_sem_enfraquecer"] = int(not p2 < p1)
        # gerações idempotentes
        it = {"id": "20261201_x", "categoria": "Proteção", "voz": "xtts_nova", "fundo": "theta", "velocidade": 112, "pausa_entre": 3.0, "criado": "01/12/2026 22:10",
              "tijolos": {"entrada": "tij.entrada.01", "nucleo": "tij.nucleo.x1", "saida": "tij.saida.02"}, "medidas": {"ducking_db_medido": 6.0, "lufs_arquivo": -16.0}}
        e1 = GF.registrar_geracao(g, it); e2 = GF.registrar_geracao(g, it)
        r["geracoes_idempotentes"] = (e1 == e2)
        g.fechar()
        ok, erros, av, cont = GF.validar(gp); r["validou_apos_praticas"] = ok; r["contagens"] = cont
        if erros: r["erros_validador"] = erros[:3]
        # nenhum nome nem título nem caminho dentro do arquivo
        raw = open(gp, "rb").read() + (open(gp + "-wal", "rb").read() if os.path.exists(gp + "-wal") else b"")
        for nm in ("Zuleide", "Aparecida", "Joãozinho", "Pereira", "Fulana", "Xavier"):
            if nm.encode("utf-8") in raw:
                r["nome_de_pessoa_no_arquivo"] += 1; r.setdefault("achados", []).append((nm, raw[max(0, raw.find(nm.encode("utf-8")) - 40):raw.find(nm.encode("utf-8")) + 40].decode("utf-8", "replace")))
        for pedaco in ("Para Zuleide", "Para Joãozinho", "Para Fulana", "C:\\Users", "AppData"):
            if pedaco.encode("utf-8") in raw:
                r["caminho_ou_titulo_no_arquivo"] += 1; r.setdefault("achados", []).append((pedaco, raw[max(0, raw.find(pedaco.encode("utf-8")) - 40):raw.find(pedaco.encode("utf-8")) + 40].decode("utf-8", "replace")))
        # exporta, relê e valida o JSON
        sys.path.insert(0, GF.CONTRATO); import validar_gep as V
        dd = V.carregar(gp); jp = os.path.join(d, "feitico.gep.json"); open(jp, "w", encoding="utf-8").write(json.dumps(dd, ensure_ascii=False))
        d2 = V.carregar(jp)
        r["json_ida_e_volta_igual"] = ({x["id"] for x in dd["nos"]} == {x["id"] for x in d2["nos"]} and {x["id"] for x in dd["arestas"]} == {x["id"] for x in d2["arestas"]}
                                       and len(dd["episodios"]) == len(d2["episodios"]))
        r["validou_json"] = not V.validar(d2)[0]
    finally:
        shutil.rmtree(d, ignore_errors=True)
    return r


def parte_pistas(n=40, semente=10):
    import motor as M
    rnd = random.Random(semente); rng = np.random.default_rng(semente)
    r = {"casos": 0, "soma_diferente_do_mix": 0, "mix_mudou_com_pistas": 0, "fundo_nao_silencioso_sem_fundo": 0, "pico_dbtp_max": -99.0, "maior_diferenca": 0.0,
         "voz_mais_forte_que_fundo_nas_falas": 0, "falhas": []}
    for i in range(n):
        dur = rnd.uniform(14, 30); nivel = rnd.choice([-45, -28, -20, -8]); voz, raj = _voz_sintetica(dur, nivel, rnd, rng)
        tipo = rnd.choice(["nenhum", "ruido_rosa", "theta", "delta", "templo"])
        f = M._fundo(tipo, dur)
        if f is not None: f = f[:len(voz)].astype(np.float32)
        m1, md1 = MX.mixar(voz, f, SR)
        m2, md2, pv, pf = MX.mixar(voz, f, SR, com_pistas=True)
        r["casos"] += 1
        dif = float(np.abs(pv + pf - m2).max()); r["maior_diferenca"] = max(r["maior_diferenca"], dif)
        if dif > 2e-4: r["soma_diferente_do_mix"] += 1
        if not np.array_equal(m1, m2): r["mix_mudou_com_pistas"] += 1
        if f is None and np.abs(pf).max() > 1e-6: r["fundo_nao_silencioso_sem_fundo"] += 1
        r["pico_dbtp_max"] = max(r["pico_dbtp_max"], md2["pico_dbtp"])
    return r


# ------------------------------------------------------------------ marcações de fala e efeitos de voz
_PAL = ["respire", "fundo", "solte", "o", "corpo", "agora", "luz", "calma", "silêncio", "escute", "devagar", "paz", "você", "está", "seguro", "aqui", "noite", "mar", "vento", "descanse"]
_EFS = ["mais alto", "sussurrando", "mais devagar", "grave", "calmo", "eco", "caverna", "firme", "suave", "hipnótico", "distante", "mais agudo", "urgente", "esquerda", "carinhoso"]


def _gerar_marcado(rnd, prof=0):
    """Devolve (texto_marcado, lista esperada [(texto, attrs)]) com blocos aninhados e parágrafos dentro dos blocos."""
    from feitico_v2 import expressao as EX
    out_t, esp = [], []
    for _ in range(rnd.randint(1, 4)):
        tipo = rnd.choice(["fala", "fala", "bloco", "paren", "alias"]) if prof < 4 else "fala"
        if tipo == "fala":
            t = " ".join(rnd.choice(_PAL) for _ in range(rnd.randint(1, 4))) + rnd.choice([".", "", "!"])
            out_t.append(t); esp.append((t, {}))
        elif tipo in ("bloco", "paren", "alias"):
            efs = rnd.sample(_EFS, rnd.randint(1, 2))
            at = {}
            for e in efs:
                at = EX.juntar(at, EX._um(e)[0])
            it, ie = _gerar_marcado(rnd, prof + 1)
            ie = [(tx, EX.juntar(at, a)) for tx, a in ie]
            pref = " + ".join(efs)
            if tipo == "bloco":
                out_t.append("{" + pref + ": " + it + "}")
            elif tipo == "paren":
                out_t.append("(" + pref + ": " + it.replace("\n\n", " ") + ")")
                ie = [(tx.replace("\n\n", " "), a) for tx, a in ie]
            else:
                if "{" in it or "(" in it or "\n" in it:
                    out_t.append("{" + pref + ": " + it + "}")
                else:
                    out_t.append("(" + it + ")[" + efs[0] + "]")
                    ie = [(tx, EX.juntar({}, EX._um(efs[0])[0])) for tx, a in ie]
                    out_t[-1] = "(" + it + ")[" + efs[0] + "]"
            esp.extend(ie)
    return " ".join(out_t), esp


def _achatar_nos(nos):
    return [(n["texto"].strip(), n["attrs"]) for n in nos if n["t"] == "fala"]


def parte_expressao(n=3000, semente=12):
    from feitico_v2 import expressao as EX, efeitos_voz as FX, conferencia as CF, loudness as LD
    rnd = random.Random(semente); rng = np.random.default_rng(semente)
    r = {"parser": {"casos": 0, "texto_diferente": 0, "efeito_diferente": 0, "exemplos": []},
         "erros": {"casos": 0, "nao_bloqueou": 0, "codigo_errado": 0, "por_tipo": {}},
         "antigos": {"roteiros": 0, "viraram_marcacao": 0, "com_erro": 0, "texto_limpo_mudou": 0},
         "dsp": {"casos": 0, "falhas": [], "db_erro_max": 0.0, "vel_erro_max_pct": 0.0, "tom_erro_max_pct": 0.0, "pan_vazamento_db_max": -200.0,
                 "sussurro_rms_dif_db": [], "sussurro_menos_periodico": 0, "sussurro_total": 0, "excecoes": 0, "nao_finito": 0},
         "sons": {"casos": 0, "falhas": []}, "montagem": {"casos": 0, "pausa_diferente": 0, "silencio_com_som": 0, "fala_sem_som": 0, "ganho_alto_errado": 0, "sussurro_nao_mais_baixo": 0}}
    # ---- parser: texto e efeitos reconstruídos de textos aninhados aleatórios
    for _ in range(n):
        t, esp = _gerar_marcado(rnd)
        a = EX.analisar(t)
        got = _achatar_nos(a["nos"])
        r["parser"]["casos"] += 1
        esp2 = [(re.sub(r"\s+", " ", x).strip(), y) for x, y in esp]
        got2 = [(re.sub(r"\s+", " ", x).strip(), y) for x, y in got]
        # funde falas vizinhas iguais (o parser funde) nos dois lados
        def fund(l):
            o = []
            for x, y in l:
                if o and o[-1][1] == y:
                    o[-1] = (o[-1][0] + " " + x, y)
                else:
                    o.append((x, y))
            return [(re.sub(r"\s+", " ", x).strip(), y) for x, y in o]
        e3, g3 = fund(esp2), fund(got2)
        if [x for x, _ in e3] != [x for x, _ in g3] or a["erros"]:
            r["parser"]["texto_diferente"] += 1
            if len(r["parser"]["exemplos"]) < 4: r["parser"]["exemplos"].append({"t": t[:140], "esp": [x for x, _ in e3][:4], "veio": [x for x, _ in g3][:4], "erros": [e["codigo"] for e in a["erros"]]})
        elif any(abs(sum(abs(float(v) - float(y.get(k, 0))) for k, v in x.items() if isinstance(v, (int, float))) ) > 1e-6 for (_, x), (_, y) in zip(e3, g3)):
            r["parser"]["efeito_diferente"] += 1
    # ---- erros: textos válidos estragados de propósito têm de ser bloqueados com o código certo
    for _ in range(n):
        t, esp = _gerar_marcado(rnd)
        if "{" not in t and "(" not in t:
            continue
        tipo = rnd.choice(["abre_sem_fechar", "fecha_sobrando", "efeito_errado", "vazio", "fundo"])
        if tipo == "abre_sem_fechar":
            i = max(t.rfind("}"), -1) if "}" in t else -1
            if i == -1:
                continue
            q = t[:i] + t[i + 1:]; ok = {"BLOCO_ABERTO", "CHAVE_ABERTA"}
        elif tipo == "fecha_sobrando":
            q = t + " }"; ok = {"BLOCO_FECHADO_SOBRANDO", "CHAVE_FECHADA_SOBRANDO"}
        elif tipo == "efeito_errado":
            m = re.search(r"[({]([a-zçãéíóú ]+?)(?: \+ [a-zçãéíóú ]+)?:", t)
            if not m or len(m.group(1)) < 6:
                continue
            nome = m.group(1); q = t.replace(nome + ":", nome[:2] + nome[3:] + ":", 1); ok = {"EFEITO_DESCONHECIDO"}
            if q == t:
                continue
        elif tipo == "vazio":
            q = t + " {sussurrando: }"; ok = {"BLOCO_VAZIO"}
        else:
            q = "{calmo: " * 8 + "texto" + "}" * 8; ok = {"PROFUNDIDADE"}
        r["erros"]["casos"] += 1
        c = CF.conferir(q + "\n\nAbra os olhos.", exigir_saida=False)
        cods = {b["codigo"] for b in c["bloqueios"]}
        d = r["erros"]["por_tipo"].setdefault(tipo, [0, 0])
        d[0] += 1
        if c["ok"]:
            r["erros"]["nao_bloqueou"] += 1
        elif not (cods & ok):
            r["erros"]["codigo_errado"] += 1
        else:
            d[1] += 1
    r["erros"]["por_tipo"] = {k: {"casos": v[0], "bloqueou_com_codigo_certo": v[1]} for k, v in r["erros"]["por_tipo"].items()}
    # ---- roteiros antigos: nada muda
    for nome, corpo in _roteiros():
        a = EX.analisar(corpo)
        r["antigos"]["roteiros"] += 1
        r["antigos"]["viraram_marcacao"] += int(a["usa"]); r["antigos"]["com_erro"] += int(bool(a["erros"]))
        if EX.texto_limpo(corpo) != corpo: r["antigos"]["texto_limpo_mudou"] += 1
    # ---- efeitos de voz com sinais
    SRX = FX.SR
    def voz(dur=2.0, f0=180.0):
        tt = np.arange(int(dur * SRX)) / SRX
        env = 0.55 + 0.45 * np.sin(2 * np.pi * 3.5 * tt) ** 2
        v = sum(np.sin(2 * np.pi * f0 * k * tt) / k for k in range(1, 7)) * 0.12 * env + 0.01 * rng.standard_normal(len(tt))
        return np.stack([v, v * 0.98], 1).astype(np.float32)
    def rms_db(x): return 20 * np.log10(np.sqrt(np.mean(np.asarray(x, np.float64) ** 2)) + 1e-12)
    D = r["dsp"]
    for _ in range(40):
        db = rnd.uniform(-10, 10); x = voz(); y = FX.aplicar(x, {"db": db}); D["casos"] += 1
        D["db_erro_max"] = max(D["db_erro_max"], abs(rms_db(y) - rms_db(x) - db))
        v = rnd.uniform(0.65, 1.4); y = FX.aplicar(x, {"vel": v}); D["casos"] += 1
        D["vel_erro_max_pct"] = max(D["vel_erro_max_pct"], abs(len(y) / len(x) - 1.0 / v) * 100)
        st = rnd.choice([-12, -7, -3, 3, 7, 12]); f = 330.0
        tt = np.arange(int(2 * SRX)) / SRX; s1 = (0.3 * np.sin(2 * np.pi * f * tt)).astype(np.float32); s1 = np.stack([s1, s1], 1)
        y = FX.aplicar(s1, {"tom": st}); D["casos"] += 1
        sp = np.abs(np.fft.rfft(y[:, 0] * np.hanning(len(y)))); fr = np.fft.rfftfreq(len(y), 1.0 / SRX)
        pico = fr[int(np.argmax(sp))]; D["tom_erro_max_pct"] = max(D["tom_erro_max_pct"], abs(pico / (f * 2 ** (st / 12.0)) - 1) * 100)
        y = FX.aplicar(x, {"pan": -1.0}); D["casos"] += 1
        D["pan_vazamento_db_max"] = max(D["pan_vazamento_db_max"], rms_db(y[:, 1]) - rms_db(y[:, 0]))
        y = FX.aplicar(x, {"sussurro": 1}); D["casos"] += 1; D["sussurro_total"] += 1
        D["sussurro_rms_dif_db"].append(round(rms_db(y) - rms_db(x), 2))
        def periodicidade(z):
            m = z[:, 0].astype(np.float64); m = m - m.mean(); ac = np.correlate(m[:20000], m[:20000], "full")[19999:]; ac = ac / (ac[0] + 1e-12)
            return float(ac[int(SRX / 400):int(SRX / 90)].max())
        if periodicidade(y) < periodicidade(x) - 0.2: D["sussurro_menos_periodico"] += 1
    y = FX.aplicar(voz(), {"rampa": "cresc"}); n0 = len(y) // 5
    if not rms_db(y[-n0:]) - rms_db(y[:n0]) >= 8: D["falhas"].append("crescendo")
    y = FX.aplicar(voz(), {"rampa": "sumindo"})
    if not rms_db(y[-len(y) // 20:]) < -50: D["falhas"].append("sumindo")
    x = voz(); y = FX.aplicar(x, {"reverb": 70})
    if not (len(y) > len(x) and rms_db(y[len(x):]) > -70): D["falhas"].append("reverb sem cauda")
    y = FX.aplicar(x, {"repetir": 3})
    if abs(len(y) / SRX - (3 * len(x) / SRX + 1.0)) > 0.05: D["falhas"].append("repetir")
    y = FX.aplicar(x, {"pausa_antes": 0.5, "pausa_depois": 0.25})
    if abs(len(y) - len(x) - int(0.75 * SRX)) > 2 or np.abs(y[:int(0.5 * SRX) - 1]).max() > 1e-6: D["falhas"].append("pausas")
    ruido = np.stack([rng.standard_normal(2 * SRX).astype(np.float32) * 0.1] * 2, 1)
    y = FX.aplicar(ruido, {"telefone": 1}); Y = np.abs(np.fft.rfft(y[:, 0])); F = np.fft.rfftfreq(len(y), 1.0 / SRX)
    X = np.abs(np.fft.rfft(ruido[:, 0]))
    if not (20 * np.log10(Y[F > 5000].mean() / X[F > 5000].mean()) < -25): D["falhas"].append("telefone deixou agudos")
    for _ in range(400):                                     # nunca quebra, nunca dá NaN, com qualquer mistura de atributos
        a = {}
        for k, lo, hi in (("db", -20, 15), ("vel", 0.5, 1.8), ("tom", -12, 12), ("eco", 0, 100), ("reverb", 0, 100), ("coro", 0, 80), ("tremolo", 0, 1), ("vibrato", 0, 1), ("corpo", -6, 8), ("brilho", -6, 8)):
            if rnd.random() < 0.35: a[k] = rnd.uniform(lo, hi)
        for k in ("sussurro", "radio", "telefone", "cinema", "estadio", "plano", "flanger", "respiro"):
            if rnd.random() < 0.15: a[k] = 1
        if rnd.random() < 0.2: a["rampa"] = rnd.choice(["cresc", "decresc", "sumindo", "surgindo"])
        if rnd.random() < 0.2: a["pan"] = rnd.choice([-1.0, 0.0, 1.0, "gira"])
        try:
            y = FX.aplicar(voz(rnd.uniform(0.3, 1.2)), a); D["casos"] += 1
            if not np.isfinite(y).all() or y.ndim != 2 or y.shape[1] != 2 or len(y) < 100: D["nao_finito"] += 1
        except Exception as e:
            D["excecoes"] += 1
            if len(D["falhas"]) < 6: D["falhas"].append(repr(e)[:100])
    # ---- sons
    for nome, (al, de, dur0) in EX.SONS.items():
        for dur in (dur0, 2.0, 10.0):
            y = FX.som(nome, dur); r["sons"]["casos"] += 1
            ok = np.isfinite(y).all() and abs(len(y) / SRX - dur) < 0.06 and np.abs(y).max() > 0.01 and np.abs(y).max() < 0.7
            if not ok and len(r["sons"]["falhas"]) < 6: r["sons"]["falhas"].append((nome, dur, float(np.abs(y).max()), len(y) / SRX))
    # ---- montagem de ponta a ponta com voz simulada: pausas exatas, silêncio sem som, volume e sussurro
    from feitico_v2 import gerar_v2 as G
    import motor as M
    tmp = tempfile.mkdtemp(prefix="fv2_expr_")
    try:
        for i in range(60):
            p1 = rnd.choice([2, 3, 4]); p2 = rnd.choice([1.0, 2.0])
            txt = f"Texto normal aqui.\n\n[pausa {p1}] Antes da pausa... e depois dela.\n\n{{sussurrando: Isto é bem baixinho.}} (mais alto: Isto sai alto.)\n\n[pausa {p2}]\n\nFim do texto."
            pasta = os.path.join(tmp, f"c{i}"); os.makedirs(os.path.join(pasta, "reserva"), exist_ok=True)
            trilha, blocos, perdidas, nfal, vu, tf = G._trilha_expressiva(txt, "xtts_nova", 112, 1.0, _stub_sintetizador(), pasta, lambda *a: None, {}, M.SR)
            x = np.concatenate(trilha); R = r["montagem"]; R["casos"] += 1
            sil = [b for b in blocos if b["tipo"] == "silencio"]
            for b in sil:
                seg = x[int((b["ini"] + 0.02) * M.SR):int((b["fim"] - 0.02) * M.SR)]      # os tempos dos blocos são arredondados em 0,01 s
                if len(seg) and np.abs(seg).max() > 1e-6: R["silencio_com_som"] += 1
            durs = sorted(round(b["fim"] - b["ini"], 2) for b in sil)
            if not all(any(abs(d - v) < 0.02 for d in durs) for v in (p1, p2, 1.2)): R["pausa_diferente"] += 1
            fal = [b for b in blocos if b["tipo"] == "fala"]
            if any(np.abs(x[int(b["ini"] * M.SR):int(b["fim"] * M.SR)]).max() < 1e-4 for b in fal): R["fala_sem_som"] += 1
            def nivel(i0):
                b = fal[i0]; return rms_db(x[int(b["ini"] * M.SR):int(b["fim"] * M.SR)])
            if len(fal) >= 6:
                if not (nivel(4) - nivel(0) > 4.0): R["ganho_alto_errado"] += 1
                if not (nivel(3) < nivel(0) - 0.5): R["sussurro_nao_mais_baixo"] += 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    D["sussurro_rms_dif_db"] = [min(D["sussurro_rms_dif_db"]), max(D["sussurro_rms_dif_db"])]
    return r


def main():
    parte = sys.argv[1] if len(sys.argv) > 1 else "tudo"
    n = int(sys.argv[2]) if len(sys.argv) > 2 else None
    fs = {"conferencia": lambda: parte_conferencia(*( (n,) if n else ())), "mixagem": lambda: parte_mixagem(n or 300),
          "sequencia": lambda: parte_sequencia(n or 3000), "catalogo": lambda: parte_catalogo(n or 600), "geracao": lambda: parte_geracao(n or 40), "diario": lambda: parte_diario(n or 2000), "novas": lambda: parte_novas(n or 400), "expressao": lambda: parte_expressao(n or 3000), "gep": lambda: parte_gep(n or 300), "pistas": lambda: parte_pistas(n or 40)}
    nomes = list(fs) if parte == "tudo" else [parte]
    saida = {}
    for k in nomes:
        saida[k] = fs[k]()
    print(json.dumps(saida, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o)))


if __name__ == "__main__":
    main()
