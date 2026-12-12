# -*- coding: utf-8 -*-
"""Repetição de verdade (Claude, 06/12/2026, pedido do doug). Infraestrutura; nada aqui é aprendizado do Nerael.

O guia NÃO lê a instrução «Diga três vezes: eu me cuido» — ele FAZ: fala a frase três vezes, uma depois da outra, com pausa entre elas.
  expandir("Diga três vezes: eu me cuido.")  ->  "eu me cuido. ... eu me cuido. ... eu me cuido."
O texto escrito na tela (livro, montar) continua como está; só a fala (e o roteiro enviado para gerar o áudio) é expandida.
Reconhece: diga / fale / repita / sussurre / entoe / pronuncie / cante / leia + (até 60 letras) + «N vezes» + «:» + a frase (até o ponto final).
N pode ser número (3) ou por extenso (duas, três, sete, nove…). Acima de MAXIMO repetições a frase fica como está (não vira um áudio infinito).
"""
from __future__ import annotations
import re

MAXIMO = 9
NUMEROS = {"uma": 1, "um": 1, "duas": 2, "dois": 2, "tres": 3, "três": 3, "quatro": 4, "cinco": 5, "seis": 6, "sete": 7, "oito": 8, "nove": 9}
_N = r"(\d{1,3}|" + "|".join(sorted(NUMEROS, key=len, reverse=True)) + r")"
_VERBO = r"(?:[Dd]iga|[Ff]ale|[Rr]epita|[Ss]ussurre|[Ee]ntoe|[Pp]ronuncie|[Cc]ante|[Ll]eia|[Dd]ig[ao])"
PADRAO = re.compile(_VERBO + r"\b([^:.\n!?]{0,60}?)\b" + _N + r"\s+vezes\b([^:.\n!?]{0,40}):\s*\{?\s*([^\n{}]+?)\s*\}?\s*(?=[.!?…](?:\s|$)|\n|$)([.!?…]?)", re.U)


def _numero(s: str) -> int:
    s = s.lower()
    return int(s) if s.isdigit() else NUMEROS.get(s, 0)


def expandir(texto: str, separador: str = " ... ") -> str:
    """troca «Diga N vezes: frase.» pela frase dita N vezes. separador: " ... " (fala) ou "\\n\\n[pausa 4]\\n\\n" (roteiro)."""
    def troca(m):
        n = _numero(m.group(2))
        frase = m.group(4).strip().rstrip(".!?… ")
        fim = m.group(5) or "."
        if not (2 <= n <= MAXIMO) or not frase:
            return m.group(0)
        return separador.join([frase + fim] * n)
    return PADRAO.sub(troca, texto or "")


def para_roteiro(texto: str, pausa: int = 4) -> str:
    return expandir(texto, "\n\n[pausa %d]\n\n" % pausa)


def contar(texto: str) -> int:
    return len(PADRAO.findall(texto or ""))


def partir(texto: str, pausa_frase: float = 5.0, pausa_fim: float = 2.5) -> list:
    """para o GUIA de concentração: devolve as falas em ordem. O que vem antes/depois fica como fala normal; cada repetição da frase vira UMA fala
    (flag frase=True), com pausa longa depois, para ser dita devagar, uma por vez: [{texto, frase, pausa_depois}]"""
    texto = texto or ""
    falas, i = [], 0
    for m in PADRAO.finditer(texto):
        n = _numero(m.group(2))
        frase = m.group(4).strip().rstrip(".!?… ")
        if not (2 <= n <= MAXIMO) or not frase:
            continue
        antes = texto[i:m.start()].strip()
        if antes:
            falas.append({"texto": antes, "frase": False, "pausa_depois": 1.5})
        for k in range(n):
            falas.append({"texto": frase[:1].upper() + frase[1:] + (m.group(5) or "."), "frase": True, "pausa_depois": pausa_frase if k < n - 1 else pausa_fim})
        i = m.end()
    resto = texto[i:].strip()
    if resto:
        falas.append({"texto": resto, "frase": False, "pausa_depois": pausa_fim})
    return falas or [{"texto": texto.strip(), "frase": False, "pausa_depois": pausa_fim}]
