# -*- coding: utf-8 -*-
"""Põe na fila da VOZ PRONTA tudo o que o Feitiço fala (guia de concentração de todas as categorias, boas-vindas). Claude, 06/12/2026.
Uso:  python -X utf8 feitico_v2\pedir_vozes.py [Categoria que vai primeiro]"""
import os
import sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
from feitico_v2 import livro as L, fala as F   # noqa: E402

primeira = sys.argv[1] if len(sys.argv) > 1 else "Amor-próprio"
n = 0
for rot in sorted(L.CATEGORIAS, key=lambda r: (r != primeira, r)):
    for et in L.guia(rot)["etapas"]:
        n += F.aquecer(et["falas"], "feminina", 0 if rot == primeira else 3)
n += F.aquecer([{"texto": L.BOAS_VINDAS}], "feminina", 4)
print("pedidos:", n, "| estado:", F.VP.estado())
