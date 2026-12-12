# -*- coding: utf-8 -*-
"""Plano para variar entradas e saídas dos roteiros e misturar as vozes do HIPNO·LAB.
planejar() só calcula (não grava). aplicar() grava com cópia de segurança e troca atômica. Claude, 01/12/2026."""
from __future__ import annotations
import glob
import os
import shutil
from . import tijolos as T, sequencia as S, vozes as V


def arquivos(pasta):
    return sorted(f for f in glob.glob(os.path.join(pasta, "[0-9]*.md")) if not os.path.basename(f).startswith("_"))


def planejar(pasta_roteiros, semente=20261201, trocar_voz=True):
    b = T.bancos()
    ent = b["entradas_orig"] + b["entradas_novas"]
    sai = b["saidas_orig"] + b["saidas_novas"]
    sono = b["sono_orig"] + b["sono_novas"]
    arqs = arquivos(pasta_roteiros)
    docs = []
    for f in arqs:
        with open(f, encoding="utf-8", newline="") as fh:
            docs.append((f, T.parse(fh.read())))
    seq_e = S.sortear(len(docs), list(range(len(ent))), semente=semente)
    cat = [T.cabecalho(d["cab"]).get("categoria") for _, d in docs]
    comuns = [k for k, c in enumerate(cat) if c != "Sono e descanso"]
    sonos = [k for k, c in enumerate(cat) if c == "Sono e descanso"]
    seq_s = dict(zip(comuns, S.sortear(len(comuns), list(range(len(sai))), semente=semente + 7)))
    seq_o = dict(zip(sonos, S.sortear(len(sonos), list(range(len(sono))), janela=10, max_frac=0.5, semente=semente + 11)))
    vozes = V.atribuir(len(docs), semente) if trocar_voz else None
    plano = []
    for k, (f, d) in enumerate(docs):
        novo = dict(d)
        if d["entrada"] is not None:
            novo["entrada"] = ent[seq_e[k]]
        if d["saida"] is not None:
            novo["saida"] = sono[seq_o[k]] if k in seq_o else sai[seq_s[k]]
        if vozes:
            novo["cab"] = T.trocar_campo(d["cab"], "voz", vozes[k])
        plano.append({"arquivo": f, "antes": T.render(d), "depois": T.render(novo), "voz": vozes[k] if vozes else None,
                      "entrada_id": seq_e[k], "reconheceu_entrada": d["entrada"] is not None,
                      "reconheceu_saida": d["saida"] is not None})
    return plano


def aplicar(plano, pasta_backup):
    os.makedirs(pasta_backup, exist_ok=True)
    n = 0
    for p in plano:
        if p["antes"] == p["depois"]:
            continue
        shutil.copy2(p["arquivo"], os.path.join(pasta_backup, os.path.basename(p["arquivo"])))
        tmp = p["arquivo"] + ".tmp"
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            f.write(p["depois"])
        os.replace(tmp, p["arquivo"])
        n += 1
    return n
