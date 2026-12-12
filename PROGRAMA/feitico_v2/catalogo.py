# -*- coding: utf-8 -*-
"""Catálogo da biblioteca à prova de queda: leitura com volta ao .bak e gravação atômica (arquivo temporário + troca),
sem nunca trocar um .bak bom por um arquivo quebrado. O motor.py de 15/11 devolve lista vazia se o JSON estiver
truncado e então SOBRESCREVE o catálogo inteiro; este módulo corrige isso para a V2. Claude, 01/12/2026."""
from __future__ import annotations
import json
import os
import shutil


def _ler(caminho):
    with open(caminho, encoding="utf-8") as f:
        dados = json.load(f)
    if not isinstance(dados, list):
        raise ValueError("catálogo não é lista")
    return dados


def ler(caminho):
    """Lista do catálogo; se o principal estiver quebrado, usa o .bak; se nada existir, lista vazia.
    Se os dois existirem e estiverem quebrados, levanta erro (não devolve vazio para ninguém sobrescrever)."""
    erros = []
    for c in (caminho, caminho + ".bak"):
        if os.path.exists(c):
            try:
                return _ler(c)
            except (OSError, ValueError) as e:
                erros.append(f"{os.path.basename(c)}: {e}")
    if erros:
        raise RuntimeError("catálogo e cópia quebrados: " + "; ".join(erros))
    return []


def gravar(caminho, itens):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    tmp = caminho + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(itens, f, ensure_ascii=False, indent=1)
        f.flush()
        os.fsync(f.fileno())
    json.load(open(tmp, encoding="utf-8"))                  # relê: só troca se o novo for JSON válido
    if os.path.exists(caminho):
        try:
            _ler(caminho)
            shutil.copy2(caminho, caminho + ".bak")         # só guarda como cópia o que está bom
        except (OSError, ValueError):
            pass
    os.replace(tmp, caminho)


def adicionar(caminho, item):
    itens = [c for c in ler(caminho) if c.get("id") != item["id"]] + [item]
    gravar(caminho, itens)
    return len(itens)
