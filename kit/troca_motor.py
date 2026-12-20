#!/usr/bin/env python3
"""Sua solução, motor trocável: a mesma tarefa com motores diferentes.

A tarefa (classificar um pedido de cliente) é sua: a regra, o formato de entrada
e saída e o registro ficam no seu código. O motor é uma peça que se troca.

  - "regra":  motor local por palavras-chave, sem IA. Funciona isolado.
  - "local":  compara o pedido com as palavras dos SEUS exemplos (textos/pedidos.json).
  - "nuvem":  lugar de um serviço externo. Vem DESLIGADO: este kit não chama
              nenhuma API. Serve para mostrar que, se a plataforma sair do ar ou
              mudar a regra, a sua solução continua com os outros motores.

Uso:
  python3 troca_motor.py "quero cancelar meu plano" [regra|local|nuvem]
  python3 troca_motor.py --todos "a fatura veio errada"
"""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CATEGORIAS = {
    "cancelamento": ["cancelar", "cancelamento", "encerrar", "sair"],
    "cobrança": ["fatura", "cobrança", "boleto", "pagamento", "cobrado", "valor"],
    "suporte": ["erro", "travou", "funciona", "acesso", "senha", "parou"],
}
EXEMPLOS = AQUI / "textos" / "pedidos.json"


def motor_regra(pedido: str) -> str:
    texto = pedido.lower()
    pontos = {c: sum(p in texto for p in ps) for c, ps in CATEGORIAS.items()}
    melhor = max(pontos, key=lambda c: (pontos[c], c))
    return melhor if pontos[melhor] else "humano"


def motor_local(pedido: str) -> str:
    """Conta quantas palavras do pedido já apareceram nos exemplos de cada categoria."""
    exemplos = json.loads(EXEMPLOS.read_text(encoding="utf-8"))
    from motor import palavras  # o mesmo motor que você abriu

    vistas = {c: set(palavras(" ".join(txts))) for c, txts in exemplos.items()}
    ws = set(palavras(pedido))
    pontos = {c: len(ws & v) for c, v in vistas.items()}
    melhor = max(pontos, key=lambda c: (pontos[c], c))
    return melhor if pontos[melhor] >= 2 else "humano"


def motor_nuvem(pedido: str) -> str:
    raise RuntimeError("motor externo desligado neste kit (nenhuma API é chamada)")


MOTORES = {"regra": motor_regra, "local": motor_local, "nuvem": motor_nuvem}


def classificar(pedido: str, motor: str = "regra") -> dict:
    """A parte que é SUA: tenta o motor pedido e, se falhar, cai no motor local e depois na regra."""
    ordem = [motor] + [m for m in ("local", "regra") if m != motor]
    tentativas = []
    for nome in ordem:
        try:
            return {"pedido": pedido, "categoria": MOTORES[nome](pedido),
                    "motor": nome, "falharam": tentativas}
        except Exception as erro:  # noqa: BLE001 — o registro é o objetivo
            tentativas.append(f"{nome}: {erro}")
    return {"pedido": pedido, "categoria": "humano", "motor": None, "falharam": tentativas}


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 1
    if argv[1] == "--todos":
        for m in MOTORES:
            print(json.dumps(classificar(argv[2], m), ensure_ascii=False))
        return 0
    motor = argv[2] if len(argv) > 2 else "regra"
    print(json.dumps(classificar(argv[1], motor), ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
