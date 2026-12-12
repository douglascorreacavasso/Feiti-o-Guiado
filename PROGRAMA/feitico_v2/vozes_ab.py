# -*- coding: utf-8 -*-
"""Teste de voz às cegas (A/B), dicionário de pronúncia e licença por voz. Claude, 01/12/2026.
Voto vira `douglas_feedback`. A ordem A/B é sorteada no servidor e só é revelada depois do voto."""
from __future__ import annotations
import json
import os
import random
import re
import time
import uuid

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(os.path.dirname(AQUI), "dados")
VOTOS = os.path.join(PASTA, "votos_vozes.jsonl")
PRON = os.path.join(PASTA, "pronuncia.json")
FRASE_PADRAO = "Respire fundo, solte o corpo, e deixe cada palavra me levar mais para dentro. Você está seguro."

# licença por voz (como a pesquisa de 30/11 leu; texto completo da CPML NÃO foi conferido)
LICENCAS = {
    "xtts": {"rotulo": "XTTS-v2 (Coqui)", "licenca": "CPML: uso NÃO comercial, e as saídas também (texto completo não conferido)",
             "aviso": "Não vender nem distribuir como produto. Selo 'não vender' nas exportações."},
    "piper": {"rotulo": "Piper (rhasspy)", "licenca": "MIT; repositório arquivado em 06/10/2025", "aviso": "Experimental: troca palavras em frases difíceis."},
    "windows": {"rotulo": "Voz do Windows (Maria, Daniel)", "licenca": "do sistema operacional", "aviso": "Rápida, no processador; menos natural."},
}


def tipo_da_voz(perfil_id, perfis):
    p = perfis.get(perfil_id) or {}
    m = p.get("motor")
    return "xtts" if m == "xtts" else ("piper" if m == "piper" else "windows")


def sortear_par(ids, rnd=None):
    rnd = rnd or random.Random()
    if len(ids) < 2:
        raise ValueError("precisa de pelo menos 2 vozes")
    a, b = rnd.sample(list(ids), 2)
    # a ordem na tela é independente da ordem do sorteio
    if rnd.random() < 0.5:
        a, b = b, a
    return {"par": str(uuid.uuid4())[:8], "A": a, "B": b}


def registrar_voto(par, a, b, escolha, frase=None, arq=None):
    """escolha: 'A', 'B' ou 'empate'. Devolve o voto gravado (com origem douglas_feedback)."""
    if escolha not in ("A", "B", "empate"):
        raise ValueError("escolha A, B ou empate")
    if a == b:
        raise ValueError("vozes iguais")
    arq = arq or VOTOS
    os.makedirs(os.path.dirname(arq), exist_ok=True)
    v = {"par": par, "A": a, "B": b, "escolha": escolha, "vencedora": a if escolha == "A" else (b if escolha == "B" else None),
         "frase": frase or FRASE_PADRAO, "origem": "douglas_feedback", "quando": time.strftime("%Y-%m-%dT%H:%M:%S")}
    with open(arq, "a", encoding="utf-8") as f:
        f.write(json.dumps(v, ensure_ascii=False) + "\n")
        f.flush()
        os.fsync(f.fileno())
    return v


def ranking(arq=None):
    """{voz: {vitorias, derrotas, empates, n, taxa}} — taxa só com n >= 5 (senão None); N sempre aparece."""
    arq = arq or VOTOS
    r = {}
    if os.path.exists(arq):
        for ln in open(arq, encoding="utf-8"):
            try:
                v = json.loads(ln)
            except ValueError:
                continue
            for lado, outro in (("A", "B"), ("B", "A")):
                voz = v[lado]
                d = r.setdefault(voz, {"vitorias": 0, "derrotas": 0, "empates": 0})
                if v["escolha"] == "empate":
                    d["empates"] += 1
                elif v["escolha"] == lado:
                    d["vitorias"] += 1
                else:
                    d["derrotas"] += 1
    for d in r.values():
        d["n"] = d["vitorias"] + d["derrotas"] + d["empates"]
        d["taxa"] = round((d["vitorias"] + 0.5 * d["empates"]) / d["n"], 3) if d["n"] >= 5 else None
    return r


# ------------------------------------------------------------------ pronúncia (só na FALA; a tela mostra o texto original)
def ler_pronuncia(arq=None):
    try:
        d = json.load(open(arq or PRON, encoding="utf-8"))
        return {str(k): str(v) for k, v in d.items() if str(k).strip() and str(v).strip()}
    except (OSError, ValueError):
        return {}


def gravar_pronuncia(d, arq=None):
    arq = arq or PRON
    limpo = {}
    for k, v in d.items():
        k, v = str(k).strip(), str(v).strip()
        if not k or not v:
            continue
        if len(k) > 60 or len(v) > 80 or re.search(r"[\[\]{}«»]", k + v):
            raise ValueError("palavra ou grafia inválida: " + k)
        limpo[k] = v
    os.makedirs(os.path.dirname(arq), exist_ok=True)
    tmp = arq + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(limpo, f, ensure_ascii=False, indent=1)
    os.replace(tmp, arq)
    return limpo


def aplicar_pronuncia(texto, d):
    """Troca palavras inteiras (sem mexer em marcas [pausa N] nem {comando}). Mais longas primeiro."""
    for k in sorted(d, key=len, reverse=True):
        texto = re.sub(r"(?<![\w])" + re.escape(k) + r"(?![\w])", d[k].replace("\\", "\\\\"), texto)
    return texto
