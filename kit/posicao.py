#!/usr/bin/env python3
"""Onde você está: consumidor ou construtor, em que degrau opera e até onde subir.

Serve para uma pessoa, uma empresa ou um órgão de governo. Responda s/n a nove
perguntas: quatro dizem em que degrau da escada AL1–AL5 você opera hoje, cinco
dizem quanto da sua IA está nas suas mãos. O programa devolve as duas coisas,
até onde dá para subir com segurança (o AL6 só aparece como próximo passo de
quem opera no AL5 com regras, dados e motor nas mãos) e o próximo passo.
Nada é enviado: tudo fica no terminal.

Uso:
  python3 posicao.py                      # pergunta uma a uma
  python3 posicao.py sssnsnnnn            # respostas de uma vez (9 letras s/n)
  python3 posicao.py sssnsnnnn --perfil empresa
"""
import sys

# Escada AL1–AL5: kit futuro2028 (ESCADA.md). AL6: leitura INEMA do kit controle-al6.
ESCADA = {
    1: "AL1 Manual — você faz tudo à mão",
    2: "AL2 Assistido — a IA ao lado, você decide cada passo",
    3: "AL3 Autônomo com controle — a IA faz a tarefa inteira, você aprova antes de valer",
    4: "AL4 Verificação — a IA faz e entrega, você só confere",
    5: "AL5 Autônomo total — a IA opera e te chama nas exceções",
    6: "AL6 (leitura INEMA) — a IA propõe melhorar o próprio trabalho; mudar as regras fica fora do alcance dela",
}

# (pergunta, lado, degrau) — "degrau" mede quanto a IA já faz; "dono" mede independência.
PERGUNTAS = [
    ("Você usa IA no trabalho toda semana?", "degrau", 2),
    ("A IA faz uma tarefa inteira e você aprova antes de valer?", "degrau", 3),
    ("Em alguma tarefa você só confere o resultado, por amostra ou no fim?", "degrau", 4),
    ("Alguma tarefa roda sozinha e só te chama nas exceções?", "degrau", 5),
    ("Você abre o terminal e roda um programa seu (ou da sua equipe)?", "dono", 0),
    ("Seus dados e regras estão em arquivos que outro sistema lê (texto, CSV, JSON)?", "dono", 0),
    ("Dá para trocar o motor de IA sem reescrever a solução?", "dono", 0),
    ("Alguma parte funciona sem internet ou isolada da plataforma?", "dono", 0),
    ("Quem muda as regras e as permissões da IA é você, não ela nem o fornecedor?", "dono", 0),
]
DADOS, MOTOR, REGRAS = 5, 6, 8  # posições das perguntas de dono que decidem o teto

PROXIMO = {
    "consumidor": "abra o motor (motor.py) e rode a troca de motor (troca_motor.py): a primeira solução sua no terminal",
    "em transição": "leve um processo para arquivos seus e garanta um motor reserva local (troca_motor.py)",
    "construtor": "suba de degrau com freio: teste isolado, revisão independente e pausa externa (kit controle-al6)",
}
# Quando você opera acima do limite, o próximo passo é recuperar as regras, nunca subir.
PROXIMO_ALERTA = "traga as regras e as permissões para as suas mãos antes de subir qualquer degrau (kit controle-al6)"
# Vale para todos, pela ESCADA.md do futuro2028.
CUIDADO = "tarefa crítica (dinheiro, saúde, contrato, dado de cliente, o que não dá para desfazer) para no AL3 ou AL4"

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
    dono = sum(s for s, (_, lado, _) in zip(sim, PERGUNTAS) if lado == "dono")
    # Degrau em que você opera: o mais alto que você respondeu sim (sem nenhum, AL1).
    degrau = max([d for s, (_, lado, d) in zip(sim, PERGUNTAS) if s and lado == "degrau"], default=1)
    # Até onde subir com segurança: sem as regras com você, AL4 (a decisão fica com você);
    # com as regras, AL5; o AL6 é o próximo passo de quem já opera no AL5 com regras, dados e motor nas mãos.
    if not sim[REGRAS]:
        teto = 4
    elif degrau == 5 and sim[DADOS] and sim[MOTOR]:
        teto = 6
    else:
        teto = 5
    alerta = ""
    if degrau > teto:
        alerta = (f"você opera no AL{degrau} sem as regras nas suas mãos: quem decide é a IA ou o fornecedor. "
                  f"Volte essa tarefa para o AL{teto} até as regras serem suas.")
    pct = round(100 * dono / 5)
    papel = "consumidor" if dono <= 1 else "construtor" if dono >= 4 else "em transição"
    return {
        "perfil": perfil, "alcance": PERFIL[perfil],
        "nas_suas_maos": pct, "papel": papel,
        "degrau": degrau, "escada": ESCADA[degrau],
        "teto": teto, "escada_teto": ESCADA[teto],
        "alerta": alerta, "proximo": PROXIMO_ALERTA if alerta else PROXIMO[papel],
        "cuidado": CUIDADO,
    }


def main(argv: list[str]) -> int:
    perfil = "pessoa"
    if "--perfil" in argv:
        i = argv.index("--perfil") + 1
        perfil = argv[i] if i < len(argv) else ""
        if perfil not in PERFIL:
            print(f"perfil: {', '.join(PERFIL)}")
            return 1
    livres = [a for a in argv[1:] if not a.startswith("--") and a not in PERFIL]
    if livres:
        respostas = livres[0]
    else:
        respostas = ""
        for i, (p, _, _) in enumerate(PERGUNTAS, 1):
            while True:
                c = input(f"{i}/{len(PERGUNTAS)} {p} [s/n] ").strip().lower()[:1]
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
    print(f"Degrau em que você opera: {a['escada']}")
    print(f"Até onde subir com segurança: {a['escada_teto']}")
    if a["alerta"]:
        print(f"Atenção: {a['alerta']}")
    print(f"Próximo passo: {a['proximo']}")
    print(f"Cuidado: {a['cuidado']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
