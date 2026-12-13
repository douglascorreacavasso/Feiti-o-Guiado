# -*- coding: utf-8 -*-
"""Gera em áudio os roteiros ainda sem áudio, pelo gerador V2 (confere antes, bloqueia fala sem voz, mixagem com ducking, medida do arquivo,
pistas separadas e grafo GEP). Substitui `motor.py --roteiros` na ficha do executor. Claude, 06/12/2026.
Uso:  python -X utf8 gerar_roteiros_v2.py [--so-conferir]
XTTS só pela trava de processo pesado (o HIPNO·LAB já respeita FORJA\\TRAVA_PROCESSO_PESADO.json)."""
import os
import sys

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from feitico_v2 import gerar_v2 as G   # noqa: E402


def main():
    so = "--so-conferir" in sys.argv
    ok, pulados = G.gerar_roteiros_pendentes_v2(log=lambda m, *a: print(m, flush=True), so_conferir=so)
    print(f"{len(ok)} ok, {len(pulados)} pulados", flush=True)
    for nome, cod in pulados:
        print("PULADO", nome, cod, flush=True)
    return 0 if not pulados else 2


if __name__ == "__main__":
    sys.exit(main())
