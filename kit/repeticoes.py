#!/usr/bin/env python3
"""Conta as repetições dos temas centrais na transcrição do vídeo de referência.

Uso: python3 conta_termos.py transcricao/transcript.txt > repeticoes.json
Cada tema junta as variações da palavra em inglês (o vídeo é em inglês).
"""
import json
import re
import sys

TEMAS = {
    "controle": r"\b(control|controls|controlled|controlling|controllable|uncontrollable)\b",
    "alinhamento": r"\b(align|aligned|alignment|misaligned|misalignment)\b",
    "poder": r"\b(power|powers|powerful)\b",
    "superinteligência": r"\b(superintelligen\w*)\b",
    "segurança": r"\b(safe|safety|unsafe)\b",
    "risco / perigo": r"\b(risk|risks|risky|danger|dangerous)\b",
    "perder / perda": r"\b(lose|losing|lost|loss)\b",
    "corrida": r"\b(race|racing)\b",
    "China": r"\b(china|chinese)\b",
    "governo": r"\b(government|governments)\b",
    "regulação / regra": r"\b(regulat\w*|rules?|laws?)\b",
    "humanos / humanidade": r"\b(human|humans|humanity)\b",
}


def main(caminho: str) -> None:
    texto = open(caminho, encoding="utf-8").read().lower()
    palavras = len(re.findall(r"\b\w+\b", texto))
    resultado = []
    for tema, padrao in TEMAS.items():
        achados = re.findall(padrao, texto)
        formas: dict[str, int] = {}
        for a in achados:
            formas[a] = formas.get(a, 0) + 1
        resultado.append({"tema": tema, "vezes": len(achados), "formas": formas})
    resultado.sort(key=lambda r: -r["vezes"])
    json.dump({"palavras_no_video": palavras, "temas": resultado,
               "maior_sequencia": maior_sequencia(texto)}, sys.stdout,
              ensure_ascii=False, indent=1)


def maior_sequencia(texto: str) -> dict:
    """A mesma frase curta dita várias vezes seguidas (ex.: "Alignment. Alignment. ...")."""
    frases = [f.strip(" .!?,\n") for f in re.split(r"[.!?]\s+", texto) if f.strip(" .!?,\n")]
    melhor, atual, palavra = 0, 0, ""
    for i, f in enumerate(frases):
        atual = atual + 1 if i and f == frases[i - 1] else 1
        if atual > melhor and len(f.split()) <= 3:
            melhor, palavra = atual, f
    return {"frase": palavra, "vezes_seguidas": melhor}


if __name__ == "__main__":
    main(sys.argv[1])
