# -*- coding: utf-8 -*-
"""Roteiro .md <-> tijolos (cabeçalho, entrada, núcleo, saída). render(parse(x)) == x nos roteiros existentes.
Escrito pelo Claude, 01/12/2026."""
from __future__ import annotations
import importlib.util
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
FONTE = os.path.join(os.path.dirname(AQUI), "roteiros_fonte")
_CACHE = {}


def bancos():
    """Entradas e saídas conhecidas: as originais do gerar.py (só lidas) + as novas do banco_aberturas."""
    if not _CACHE:
        sys.dont_write_bytecode = True
        if FONTE not in sys.path:
            sys.path.insert(0, FONTE)
        spec = importlib.util.spec_from_file_location("feitico_gerar_orig", os.path.join(FONTE, "gerar.py"))
        g = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(g)
        from . import banco_aberturas as B
        _CACHE["gerar"] = g
        _CACHE["entradas_orig"] = [e.strip() for e in g.ENTRADAS]
        _CACHE["saidas_orig"] = [e.strip() for e in g.SAIDAS]
        _CACHE["sono_orig"] = [e.strip() for e in g.SAIDA_SONO]
        _CACHE["entradas_novas"] = [e.strip() for e in B.ENTRADAS_NOVAS]
        _CACHE["saidas_novas"] = [e.strip() for e in B.SAIDAS_NOVAS]
        _CACHE["sono_novas"] = [e.strip() for e in B.SAIDAS_SONO_NOVAS]
    return _CACHE


def parse(md):
    """Devolve dict: cab (até a linha '---' inclusive), entrada, nucleo, saida (None se não reconhecida), fim."""
    md = md.replace("\r", "")
    i = md.find("\n---\n")
    cab, corpo = (md[:i + 5], md[i + 5:]) if i >= 0 else ("", md)
    b = bancos()
    todas_e = b["entradas_orig"] + b["entradas_novas"]
    todas_s = b["saidas_orig"] + b["saidas_novas"] + b["sono_orig"] + b["sono_novas"]
    fim = "\n" if corpo.endswith("\n") else ""
    c = corpo.rstrip("\n")
    entrada = next((e for e in sorted(todas_e, key=len, reverse=True) if c.startswith(e + "\n\n")), None)
    resto = c[len(entrada) + 2:] if entrada else c
    saida = next((s for s in sorted(todas_s, key=len, reverse=True) if resto.endswith("\n\n" + s)), None)
    nucleo = resto[:-(len(saida) + 2)] if saida else resto
    return {"cab": cab, "entrada": entrada, "nucleo": nucleo, "saida": saida, "fim": fim}


def render(t):
    partes = [p for p in (t["entrada"], t["nucleo"], t["saida"]) if p is not None]
    return t["cab"] + "\n\n".join(partes) + t["fim"]


def cabecalho(cab):
    d = {}
    for ln in cab.replace("\r", "").split("\n"):
        if ln.strip() == "---":
            break
        if ":" in ln:
            k, v = ln.split(":", 1)
            d[k.strip().lower()] = v.strip()
    return d


def trocar_campo(cab, campo, valor):
    linhas = cab.split("\n")
    for k, ln in enumerate(linhas):
        if ln.lower().startswith(campo + ":"):
            linhas[k] = f"{campo}: {valor}"
            return "\n".join(linhas)
    return cab


# ------------------------------------------------------------------ catálogo de tijolos (tela Montar) e identificação (Diário)
def _indices():
    b = bancos()
    return (b["entradas_orig"] + b["entradas_novas"], b["saidas_orig"] + b["saidas_novas"], b["sono_orig"] + b["sono_novas"])


def nucleos():
    """Técnicas (núcleos) do gerar.py: id, técnica, fonte, texto com «ALVO»/«FRASE»/«IMAGEM» e as intenções prontas."""
    bancos()
    g = _CACHE["gerar"]
    out = []
    for grupo, lista in (("Livro-base", g.T_BASE), ("Esotérico", g.T_ESO), ("Magia popular", g.T_POP)):
        for t in lista:
            out.append({"id": t["id"], "grupo": grupo, "tecnica": t["tecnica"], "fonte": t["fonte"], "nucleo": t["nucleo"].strip(),
                        "intencoes": [{k: v for k, v in i.items() if k in ("titulo", "categoria", "alvo", "frase", "imagem")} for i in t["intencoes"]]})
    return out


def identificar(corpo, tecnica_id=None):
    """Ids dos tijolos de um texto: tij.entrada.NN, tij.saida.NN / tij.sono.NN, tij.nucleo.<id>. Só os que reconhece."""
    ent, sai, sono = _indices()
    t = parse("x\n---\n" + (corpo or "").replace("\r", ""))
    ids = {}
    if t["entrada"] is not None:
        ids["entrada"] = "tij.entrada.%02d" % ent.index(t["entrada"])
    if t["saida"] is not None:
        ids["saida"] = ("tij.saida.%02d" % sai.index(t["saida"])) if t["saida"] in sai else ("tij.sono.%02d" % sono.index(t["saida"]))
    ids["nucleo"] = "tij.nucleo." + (tecnica_id or "livre")
    c = (corpo or "").replace("\r", "")
    total = max(1, len(c))
    ids["fracoes"] = [round(len(t["entrada"] or "") / total, 3), round((len(t["entrada"] or "") + len(t["nucleo"])) / total, 3)]
    return ids


def tecnica_do_texto(corpo):
    """Acha a técnica cujo núcleo (com as marcas preenchidas) está dentro do texto; None se não achar."""
    c = (corpo or "").replace("\r", "")
    for n in nucleos():
        pedaco = n["nucleo"].split("\n\n")[0][:40]
        if pedaco and "«" not in pedaco and pedaco in c:
            return n["id"]
    return None
