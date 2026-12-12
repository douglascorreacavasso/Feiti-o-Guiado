# -*- coding: utf-8 -*-
"""Mistura de vozes femininas e masculinas do HIPNO·LAB (pedido do doug em 01/12/2026).
Só vozes já desenvolvidas e aprovadas no LAB AutoHipnose (notas do doug de 15 e 16/11, nos comentários de tts_voz.py).
Alterna o gênero a cada roteiro e nunca repete a mesma voz em seguida."""
from .sequencia import sortear

FEMININAS = {"xtts_nova": 1.0, "xtts_tammy": 1.0}      # 08/12: só as femininas APROVADAS pelo doug na página de vozes de 30/11 (Asya e Henriette saíram)
MASCULINAS = {"xtts_aaron": 1.0, "xtts_baldur": 0.95, "xtts_luis": 0.85}


def atribuir(n, semente=20261201):
    """Lista de n vozes: feminina, masculina, feminina... (a mais aprovada aparece mais, sem repetir em seguida)."""
    fem = sortear((n + 1) // 2, list(FEMININAS), janela=12, max_frac=0.5, semente=semente, pesos=FEMININAS)
    mas = sortear(n // 2, list(MASCULINAS), janela=12, max_frac=0.5, semente=semente + 1, pesos=MASCULINAS)
    return [fem[i // 2] if i % 2 == 0 else mas[i // 2] for i in range(n)]
