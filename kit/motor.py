#!/usr/bin/env python3
"""Abra o motor: um modelo de linguagem de brinquedo, em Python puro.

Um modelo de linguagem aprende, a partir de um texto, qual palavra costuma vir
depois de qual. Este aqui faz exatamente isso, em escala mínima, para você ver
as peças: o TEXTO que ele leu (os dados), a TABELA que ele montou (os "pesos")
e a ESCOLHA da próxima palavra (a geração). Nada é baixado, nada sai da máquina.

Uso:
  python3 motor.py treinar textos/exemplo.txt pesos.json
  python3 motor.py gerar pesos.json "quem controla" 12
  python3 motor.py olhar pesos.json controle
"""
import json
import random
import re
import sys
from collections import Counter, defaultdict


def palavras(texto: str) -> list[str]:
    return re.findall(r"[a-záéíóúâêôãõç0-9]+", texto.lower())


def treinar(texto: str) -> dict[str, dict[str, int]]:
    """Conta, para cada par de palavras seguidas, quantas vezes ele aparece."""
    tabela: dict[str, Counter] = defaultdict(Counter)
    ws = palavras(texto)
    for a, b in zip(ws, ws[1:]):
        tabela[a][b] += 1
    return {a: dict(c) for a, c in tabela.items()}


def proxima(pesos: dict, palavra: str, sorteio: random.Random) -> str | None:
    opcoes = pesos.get(palavra)
    if not opcoes:
        return None
    candidatas = sorted(opcoes)
    return sorteio.choices(candidatas, weights=[opcoes[c] for c in candidatas])[0]


def gerar(pesos: dict, inicio: str, n: int, semente: int = 7) -> str:
    """Mesma semente = mesma saída: o motor é reproduzível porque é seu."""
    sorteio = random.Random(semente)
    saida = palavras(inicio)
    for _ in range(n):
        p = proxima(pesos, saida[-1], sorteio) if saida else None
        if p is None:
            break
        saida.append(p)
    return " ".join(saida)


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(__doc__)
        return 1
    cmd = argv[1]
    if cmd == "treinar":
        pesos = treinar(open(argv[2], encoding="utf-8").read())
        json.dump(pesos, open(argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        pares = sum(len(v) for v in pesos.values())
        print(f"motor treinado: {len(pesos)} palavras, {pares} pares → {argv[3]}")
    elif cmd == "gerar":
        pesos = json.load(open(argv[2], encoding="utf-8"))
        n = int(argv[4]) if len(argv) > 4 else 12
        print(gerar(pesos, argv[3], n))
    elif cmd == "olhar":
        pesos = json.load(open(argv[2], encoding="utf-8"))
        opcoes = pesos.get(argv[3].lower(), {})
        total = sum(opcoes.values()) or 1
        for w, c in sorted(opcoes.items(), key=lambda x: (-x[1], x[0])):
            print(f"  {argv[3]} → {w:<14} {c:>3}  ({100 * c / total:.0f}%)")
        if not opcoes:
            print("  o motor nunca viu essa palavra seguida de outra")
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
