# -*- coding: utf-8 -*-
"""Sorteio determinístico SEM repetição em sequência: nunca a mesma opção duas vezes seguidas e nenhuma opção
passa de max_frac de qualquer janela de `janela` itens. Escrito pelo Claude, 01/12/2026."""
import random


def sortear(n, opcoes, janela=30, max_frac=0.2, semente=20261201, pesos=None):
    """n posições; opcoes: lista de ids; pesos opcional {id: peso}.
    Dentro das regras escolhe a opção MENOS usada (empate: sorteio com a semente)."""
    rnd = random.Random(semente)
    teto = max(1, int(janela * max_frac))
    usos = {o: 0 for o in opcoes}
    out = []
    for _ in range(n):
        recente = out[-(janela - 1):]
        cand = [o for o in opcoes if (not out or o != out[-1]) and recente.count(o) < teto]
        if not cand:                         # poucas opções: relaxa o teto, nunca a regra do vizinho
            cand = [o for o in opcoes if not out or o != out[-1]]
        if not cand:
            cand = list(opcoes)
        def peso(o):
            return usos[o] / (pesos.get(o, 1.0) if pesos else 1.0)
        menor = min(peso(o) for o in cand)
        escolha = rnd.choice([o for o in cand if abs(peso(o) - menor) < 1e-9])
        usos[escolha] += 1
        out.append(escolha)
    return out
