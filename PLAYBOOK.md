# PLAYBOOK — Visão AL6, da pasta vazia ao kit funcionando

Este playbook mostra como construir o kit do zero: um motor de linguagem de brinquedo, uma solução com motor
trocável, o diagnóstico de posição na escada AL1–AL6 e o contador de repetições. Tudo em Python 3.10+, sem
dependência externa, sem internet e sem API.

## 1. A árvore de pastas

```
visao-al6/
├── README.md            o que é, comandos, processo
├── VISAO.md             a visão, as chamadas e a contagem
├── PLAYBOOK.md          este arquivo
├── fonte/
│   └── repeticoes.json  resultado da contagem (os números publicados)
└── kit/
    ├── motor.py         treinar / olhar / gerar
    ├── troca_motor.py   a tarefa com 3 motores e queda para o local
    ├── posicao.py       9 perguntas → papel, % nas suas mãos, degrau e teto
    ├── repeticoes.py    conta temas numa transcrição
    ├── test_kit.py      15 testes
    └── textos/
        ├── exemplo.txt  o texto que o motor lê
        └── pedidos.json exemplos de pedidos por categoria
```

## 2. Os passos

1. **Motor (`kit/motor.py`).** `treinar(texto)` conta pares de palavras seguidas (`{"controle": {"garante": 1, …}}`):
   são os "pesos". `gerar(pesos, inicio, n, semente)` sorteia a próxima palavra pelos pesos com `random.Random(semente)`,
   para a saída ser reproduzível. `olhar` mostra a porcentagem de cada palavra seguinte.
2. **Motor trocável (`kit/troca_motor.py`).** Três funções com a mesma assinatura (`pedido → categoria`):
   `motor_regra` (palavras-chave), `motor_local` (vocabulário dos exemplos em `pedidos.json`) e `motor_nuvem`
   (levanta erro: desligado). `classificar` tenta o motor pedido e cai nos locais, anotando quem falhou.
   O que não se reconhece vai para `"humano"`.
3. **Posição (`kit/posicao.py`).** Nove perguntas s/n: quatro de "degrau", uma por degrau da escada (ajuda
   toda semana = AL2, aprova antes = AL3, só confere = AL4, roda sozinha e chama nas exceções = AL5), e cinco de
   "dono" (terminal, dados portáveis, motor trocável, algo isolado, regras suas). Papel: 0–1 dono = consumidor,
   4–5 = construtor. Saída em duas partes: o degrau em que você opera (o mais alto com sim) e até onde subir com
   segurança (sem regras suas, AL4; com regras, AL5; o AL6 só como próximo passo de quem opera no AL5 com regras,
   dados e motor nas mãos). Operar acima do teto gera um alerta.
4. **Repetições (`kit/repeticoes.py`).** Um dicionário `tema → regex` com as variações em inglês. Saída JSON
   ordenada por vezes. Rode na transcrição e grave em `fonte/repeticoes.json`.
5. **Testes (`kit/test_kit.py`).** Um teste por comportamento, mais um que trava os números publicados
   (`controle 22`, `alinhamento 17`, `superinteligência 10`): se a contagem mudar, guia e vídeo têm de mudar junto.

## 3. Comandos

```bash
cd kit
python3 -m unittest -v
python3 motor.py treinar textos/exemplo.txt pesos.json
python3 motor.py olhar pesos.json controle
python3 motor.py gerar pesos.json "quem" 12
python3 troca_motor.py --todos "fui cobrado duas vezes"
python3 posicao.py sssssssss --perfil governo
python3 repeticoes.py minha-transcricao.txt > ../fonte/repeticoes.json
```

## 4. Prompt para o Claude Code ou o Codex

> Crie na pasta atual o kit descrito neste PLAYBOOK, em Python 3.10+ sem dependências externas. Nada pode
> usar internet, API ou serviço externo: o motor "nuvem" levanta erro de propósito. Escreva os testes primeiro,
> rode `python3 -m unittest -v` e só me mostre o resultado quando os 12 passarem.

## 5. Diagrama

```mermaid
flowchart LR
  P[pedido do cliente] --> C{classificar}
  C -->|motor pedido| N[nuvem: desligado]
  N -.falhou.-> R[regra local]
  C --> L[motor local]
  R --> S[categoria + registro]
  L --> S
```

## 6. Agendamento

Nenhum. O kit roda quando você chama. Para recontar outra transcrição, rode o passo 4 de novo e atualize o
teste dos números.
