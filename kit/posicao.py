#!/usr/bin/env python3
"""Onde você está: consumidor ou construtor, e em que degrau AL1–AL6.

Serve para uma pessoa, uma empresa ou um órgão de governo. Responda s/n a oito
perguntas; o programa devolve quanto da sua IA está nas suas mãos, em que degrau
da escada você opera e o próximo passo. Nada é enviado: tudo fica no terminal.

Uso:
  python3 posicao.py                     # pergunta uma a uma
  python3 posicao.py sssnnsnn            # respostas de uma vez (8 letras s/n)
  python3 posicao.py sssnnsnn --perfil empresa
"""
import sys

# Escada AL1–AL5: kit futuro2028 (ESCADA.md). AL6: leitura INEMA do kit controle-al6.
ESCADA = {
    1: "AL1 Manual — você faz tudo à mão",
    2: "AL2 Assistido — a IA ao lado, você decide cada passo",
    3: "AL3 Autônomo com controle — a IA faz, você aprova antes de valer",
    4: "AL4 Verificação — a IA faz e entrega, você confere",
    5: "AL5 Autônomo total — a IA opera e te chama nas exceções",
    6: "AL6 (leitura INEMA) — a IA propõe melhorar o próprio trabalho; mudar as regras fica fora do alcance dela",
}

# (pergunta, lado) — "dono" mede independência; "degrau" mede quanto a IA já faz.
PERGUNTAS = [
    ("Você usa IA no trabalho toda semana?", "degrau"),
    ("A IA faz uma tarefa inteira e você só aprova ou confere?", "degrau"),
    ("Alguma tarefa roda sozinha e só te chama nas exceções?", "degrau"),
    ("Você abre o terminal e roda um programa seu (ou da sua equipe)?", "dono"),
    ("Seus dados e regras estão em arquivos que outro sistema lê (texto, CSV, JSON)?", "dono"),
    ("Dá para trocar o motor de IA sem reescrever a solução?", "dono"),
    ("Alguma parte funciona sem internet ou isolada da plataforma?", "dono"),
    ("Quem muda as regras e as permissões da IA é você, não ela nem o fornecedor?", "dono"),
]

PROXIMO = {
    "consumidor": "abra o motor (motor.py) e rode a troca de motor (troca_motor.py): a primeira solução sua no terminal",
    "em transição": "leve um processo para arquivos seus e garanta um motor reserva local (troca_motor.py)",
    "construtor": "suba de degrau com freio: teste isolado, revisão independente e pausa externa (kit controle-al6)",
}

PERFIL = {
    "pessoa": "seu trabalho",
    "empresa": "a operação da empresa",
    "governo": "o serviço público e os dados do cidadão",
}


def avaliar(respostas: str, perfil: str = "pessoa") -> dict:
    r = respostas.strip().lower()
    if len(r) != len(PERGUNTAS) or set(r) - {"s", "n"}:
        raise ValueError(f"preciso de {len(PERGUNTAS)} letras s/n, recebi {respostas!r}")
    sim = [c == "s" for c in r]
    dono = sum(s for s, (_, lado) in zip(sim, PERGUNTAS) if lado == "dono")
    usa, inteira, sozinha = sim[0], sim[1], sim[2]
    degrau = 1 + usa + (usa and inteira) + (usa and inteira and sozinha)
    # AL5 e AL6 pedem que as regras fiquem com você: sem isso, não passa do AL4.
    if degrau == 4 and sozinha and sim[7]:
        degrau = 5 if dono < 5 else 6
    pct = round(100 * dono / 5)
    papel = "consumidor" if dono <= 1 else "construtor" if dono >= 4 else "em transição"
    return {
        "perfil": perfil, "alcance": PERFIL[perfil],
        "nas_suas_maos": pct, "papel": papel,
        "degrau": degrau, "escada": ESCADA[degrau], "proximo": PROXIMO[papel],
    }


def main(argv: list[str]) -> int:
    perfil = "pessoa"
    if "--perfil" in argv:
        perfil = argv[argv.index("--perfil") + 1]
        if perfil not in PERFIL:
            print(f"perfil: {', '.join(PERFIL)}")
            return 1
    livres = [a for a in argv[1:] if not a.startswith("--") and a not in PERFIL]
    if livres:
        respostas = livres[0]
    else:
        respostas = ""
        for i, (p, _) in enumerate(PERGUNTAS, 1):
            while True:
                c = input(f"{i}/8 {p} [s/n] ").strip().lower()[:1]
                if c in ("s", "n"):
                    respostas += c
                    break
    try:
        a = avaliar(respostas, perfil)
    except ValueError as erro:
        print(erro)
        return 1
    print(f"\nPerfil: {a['perfil']} ({a['alcance']})")
    print(f"Nas suas mãos: {a['nas_suas_maos']}% — você está como {a['papel'].upper()}")
    print(f"Degrau: {a['escada']}")
    print(f"Próximo passo: {a['proximo']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
