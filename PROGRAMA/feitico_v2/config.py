# -*- coding: utf-8 -*-
"""Configurações do Feitiço Guiado V2 (dados/config.json). Valida faixas; nunca deixa desligar o aviso de cuidado.
Escrito pelo Claude, 01/12/2026."""
from __future__ import annotations
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(os.path.dirname(AQUI), "dados")
ARQ = os.path.join(PASTA, "config.json")

PADRAO = {"alvo_lufs": -16.0, "teto_dbtp": -1.0, "ducking_db": 6.0, "ataque_ms": 80.0, "soltura_ms": 600.0, "fade_entrada_s": 2.0,
          "fade_saida_s": 5.0, "velocidade": 112, "pausa_entre": 3.0, "voz_padrao": "mistura", "fundo_padrao": "theta"}
FAIXAS = {"alvo_lufs": (-23.0, -12.0), "teto_dbtp": (-6.0, -0.5), "ducking_db": (0.0, 12.0), "ataque_ms": (10.0, 500.0),
          "soltura_ms": (100.0, 3000.0), "fade_entrada_s": (0.0, 10.0), "fade_saida_s": (0.0, 15.0), "velocidade": (60, 200), "pausa_entre": (0.0, 10.0)}
FIXOS = {"aviso_cuidado": True, "botao_voltar_ao_corpo": True, "selo_nao_vender_xtts": True}     # não podem ser desligados


def ler(arq=None):
    arq = arq or ARQ
    d = dict(PADRAO)
    try:
        with open(arq, encoding="utf-8") as f:
            x = json.load(f)
        for k, v in x.items():
            if k in PADRAO:
                d[k] = v
    except (OSError, ValueError):
        pass
    d.update(FIXOS)
    return d


def gravar(novo, arq=None):
    """Valida e grava. Devolve (config, erros). Chaves fora do padrão e tentativas de desligar os FIXOS são recusadas."""
    arq = arq or ARQ
    erros = []
    atual = ler(arq)
    for k, v in (novo or {}).items():
        if k in FIXOS:
            if v is not True:
                erros.append(f"'{k}' não pode ser desligado")
            continue
        if k not in PADRAO:
            erros.append(f"'{k}' não existe")
            continue
        if k in FAIXAS:
            try:
                v = float(v)
            except (TypeError, ValueError):
                erros.append(f"'{k}' precisa ser número")
                continue
            lo, hi = FAIXAS[k]
            if not lo <= v <= hi:
                erros.append(f"'{k}' fora de {lo} a {hi}")
                continue
            if k == "velocidade":
                v = int(v)
        elif not isinstance(v, str) or not v.strip():
            erros.append(f"'{k}' precisa ser texto")
            continue
        atual[k] = v
    if erros:
        return atual, erros
    os.makedirs(os.path.dirname(arq), exist_ok=True)
    tmp = arq + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump({k: atual[k] for k in PADRAO}, f, ensure_ascii=False, indent=1)
    os.replace(tmp, arq)
    return atual, []
