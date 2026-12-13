# -*- coding: utf-8 -*-
"""Diário de práticas e aprendizado do Feitiço Guiado V2 (Claude, 01/12/2026).
Eventos em dados/diario.jsonl (só acrescenta, nunca reescreve). Regras de honestidade estatística (plano do item 31):
- prática sem ficha ("Pular") NÃO muda peso; "adormeci" é estado, NÃO é falha (não muda peso);
- o peso de um tijolo é a DIFERENÇA para a média do próprio doug (não a nota absoluta), só com N >= 5 práticas, e o N sempre aparece;
- "Voltar ao corpo agora" (Esc) grava falha SÓ no tijolo do momento em que foi apertado;
- 15% de exploração sorteia um tijolo pouco usado, para o grafo não virar bolha;
- nada é apagado; nota ruim enfraquece, não remove.
Nome de pessoa nunca é gravado aqui (modo outra pessoa usa 'pessoa_1')."""
from __future__ import annotations
import json
import os
import random
import time
import uuid

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(os.path.dirname(AQUI), "dados")
ARQ = os.path.join(PASTA, "diario.jsonl")
N_MIN = 5
EXPLORACAO = 0.15


def _caminho(arq=None):
    return arq or ARQ


def acrescentar(evento, arq=None):
    arq = _caminho(arq)
    os.makedirs(os.path.dirname(arq), exist_ok=True)
    evento = dict(evento)
    evento.setdefault("quando", time.strftime("%Y-%m-%dT%H:%M:%S"))
    with open(arq, "a", encoding="utf-8") as f:
        f.write(json.dumps(evento, ensure_ascii=False) + "\n")
        f.flush()
        os.fsync(f.fileno())
    return evento


def eventos(arq=None):
    arq = _caminho(arq)
    out = []
    if not os.path.exists(arq):
        return out
    with open(arq, encoding="utf-8") as f:
        for ln in f:
            ln = ln.strip()
            if not ln:
                continue
            try:
                out.append(json.loads(ln))
            except ValueError:
                continue                                  # linha truncada por queda: ignora só ela
    return out


def iniciar(item_id, titulo="", tijolos=None, categoria="", voz="", fundo="", arq=None):
    pid = "p" + uuid.uuid4().hex[:10]
    acrescentar({"ev": "inicio", "pratica": pid, "item": item_id, "titulo": titulo, "tijolos": tijolos or {}, "categoria": categoria,
                 "voz": voz, "fundo": fundo, "hora": time.strftime("%H")}, arq)
    return pid


def terminar(pratica, ate_o_fim=False, voltou_ao_corpo=False, posicao_frac=None, marcas=None, arq=None):
    return acrescentar({"ev": "fim", "pratica": pratica, "ate_o_fim": bool(ate_o_fim), "voltou_ao_corpo": bool(voltou_ao_corpo),
                        "posicao_frac": posicao_frac, "marcas": marcas or []}, arq)


def ficha(pratica, nitidez=None, momento_forte=None, emocoes=None, corpo=None, incomodo=False, incomodo_texto="", adormeci=False,
          pulou=False, arq=None):
    n = None
    if nitidez not in (None, ""):
        n = int(nitidez)
        if not 1 <= n <= 5:
            raise ValueError("nitidez vai de 1 a 5 (1 = nenhuma imagem)")
    return acrescentar({"ev": "ficha", "pratica": pratica, "nitidez": n, "momento_forte": momento_forte, "emocoes": emocoes or [],
                        "corpo": corpo or [], "incomodo": bool(incomodo), "incomodo_texto": incomodo_texto, "adormeci": bool(adormeci),
                        "pulou": bool(pulou)}, arq)


def praticas(arq=None):
    """Junta os eventos por prática (na ordem em que começaram)."""
    por = {}
    ordem = []
    for e in eventos(arq):
        p = e.get("pratica")
        if not p:
            continue
        if p not in por:
            por[p] = {"pratica": p}
            ordem.append(p)
        d = por[p]
        if e["ev"] == "inicio":
            d.update({k: e.get(k) for k in ("item", "titulo", "tijolos", "categoria", "voz", "fundo", "hora", "quando")})
        elif e["ev"] == "fim":
            d.update({k: e.get(k) for k in ("ate_o_fim", "voltou_ao_corpo", "posicao_frac", "marcas")})
        elif e["ev"] == "ficha":
            d["ficha"] = {k: e.get(k) for k in ("nitidez", "momento_forte", "emocoes", "corpo", "incomodo", "incomodo_texto", "adormeci", "pulou")}
    return [por[p] for p in ordem if "item" in por[p]]


def nota_calculada(p):
    """Nota de 0 a 1 de uma prática, ou None se ela NÃO deve mexer em peso."""
    f = p.get("ficha")
    if p.get("voltou_ao_corpo"):
        return 0.0 if not f or f.get("nitidez") is None else min(0.2, (f["nitidez"] - 1) / 4 * 0.2)
    if not f or f.get("pulou"):
        return None                                       # "Pular" grava só que ouviu até o fim
    if f.get("adormeci"):
        return None                                       # adormecer é estado, não falha
    if f.get("nitidez") is None:
        return None
    n = (f["nitidez"] - 1) / 4.0
    return round(0.6 * n + 0.4 * (0.0 if f.get("incomodo") else 1.0), 4)


def _tijolos_da_pratica(p):
    t = p.get("tijolos") or {}
    base = [t[k] for k in ("entrada", "nucleo", "saida") if t.get(k)]
    base += ["voz." + p["voz"]] if p.get("voz") else []
    base += ["fundo." + p["fundo"]] if p.get("fundo") else []
    base += ["cat." + p["categoria"]] if p.get("categoria") else []
    base += ["hora." + str(p["hora"]) + "h"] if p.get("hora") else []
    return base


def _momento(p):
    """Em qual tijolo estava quando apertou 'Voltar ao corpo agora' (aproximação pela posição no texto)."""
    fr = (p.get("tijolos") or {}).get("fracoes")
    pos = p.get("posicao_frac")
    t = p.get("tijolos") or {}
    if pos is None or not fr:
        return None
    if pos < fr[0] and t.get("entrada"):
        return t["entrada"]
    if pos < fr[1] and t.get("nucleo"):
        return t["nucleo"]
    return t.get("saida")


def pesos(arq=None):
    """{tijolo: {n, media, peso, motivo}} calculado do zero a cada vez (nada guardado, nada a corromper)."""
    ps = praticas(arq)
    notas = {}
    todas = []
    for p in ps:
        nota = nota_calculada(p)
        if nota is None:
            continue
        todas.append(nota)
        if p.get("voltou_ao_corpo"):
            alvo = _momento(p)                            # a falha vai SÓ para o tijolo do momento
            for tij in ([alvo] if alvo else _tijolos_da_pratica(p)):
                notas.setdefault(tij, []).append(nota)
            continue
        for tij in _tijolos_da_pratica(p):
            notas.setdefault(tij, []).append(nota)
    mu = sum(todas) / len(todas) if todas else None
    out = {}
    for tij, ns in notas.items():
        media = sum(ns) / len(ns)
        peso = round(media - mu, 4) if (len(ns) >= N_MIN and mu is not None) else None
        out[tij] = {"n": len(ns), "media": round(media, 4), "peso": peso,
                    "motivo": (f"diferença para a sua média ({mu:.2f}) com N={len(ns)}" if peso is not None else f"ainda sem tendência: N={len(ns)} (mínimo {N_MIN})")}
    return {"media_geral": None if mu is None else round(mu, 4), "n_com_nota": len(todas), "n_praticas": len(ps), "tijolos": out}


def sugerir(tipo, opcoes, arq=None, semente=None):
    """Escolhe um tijolo de `tipo` ('entrada', 'saida', 'sono') entre `opcoes` (ids). Devolve {id, motivo, exploracao}."""
    rnd = random.Random(semente)
    P = pesos(arq)["tijolos"]
    usos = {o: P.get(o, {}).get("n", 0) for o in opcoes}
    if rnd.random() < EXPLORACAO:
        menor = min(usos.values())
        poucos = [o for o in opcoes if usos[o] == menor]
        e = rnd.choice(poucos)
        return {"id": e, "exploracao": True, "motivo": f"exploração (15%): tijolo pouco usado, N={usos[e]}"}
    comtend = [(P[o]["peso"], o) for o in opcoes if o in P and P[o]["peso"] is not None]
    if comtend:
        pe, e = max(comtend)
        return {"id": e, "exploracao": False, "motivo": f"melhor tendência até agora: {pe:+.2f} sobre a sua média, N={P[e]['n']}"}
    menor = min(usos.values())
    e = rnd.choice([o for o in opcoes if usos[o] == menor])
    return {"id": e, "exploracao": False, "motivo": "partida fria: ainda não há tendência (N < %d); sorteado entre os menos usados" % N_MIN}
