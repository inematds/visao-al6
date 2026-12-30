# Visão AL6 — quem só consome IA é controlado por ela

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Visão AL6: não só consuma a IA](guia/assets/banner.jpg)](https://inematds.github.io/visao-al6/guia/)

## O que é

> 🪜 **A escada completa, do AL1 ao AL7, com exemplos e quando subir de nível:** [Níveis de autonomia da IA](https://www.inema.club/ia/niveis-de-autonomia-da-ia/), no INEMA.CLUB. É a definição atual da escada; se algum nível estiver descrito de outro jeito aqui, vale a de lá.

Você usa IA todo dia, mas as regras dela são de outra pessoa: a plataforma decide o que ela pode fazer, e o
debate sobre alinhamento mostra que nem quem a constrói garante que consegue pará-la. Este projeto junta a
**visão do Nei Maldaner (INEMA)** sobre isso e um **kit de terminal** para você abrir o motor da IA, montar uma
solução sua com motor trocável e descobrir onde você (ou sua empresa, ou seu órgão público) está na escada
**AL1 → AL6**. Tudo roda no seu computador com Python 3.10+, sem internet, sem login e sem chamar serviço externo.

- **A visão, as chamadas e as palavras que mais se repetem no debate:** [VISAO.md](VISAO.md)
- **O kit:** pasta [`kit/`](kit/) (baixe o repositório inteiro: um teste confere os números de `fonte/`)

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/visao-al6/guia/**

## Pedido para colar na sua IA

O pedido completo, com botão de copiar, está na seção "Na prática" do guia.

## Quanto custa

O guia e o kit são gratuitos e os programas rodam no seu computador sem cobrança por uso. No jeito mais fácil, você cola um pedido no Claude Code ou no Codex, que vêm com a assinatura do Claude ou do ChatGPT; confira o preço no site oficial. Pelo terminal, dá para usar sem assinatura.

- **🧠 IA:** O Claude Code ou o Codex lê o kit, explica as peças, roda os comandos com o seu sim e comenta o resultado. Isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** Motor de brinquedo, troca de motor, nove perguntas da escada, contador de palavras e testes. Tudo em Python, sem internet, sem conta e sem gastar IA.

## O que vem no kit

Este kit serve para você ver a IA por dentro, testar um motor trocável e saber quanto dela está nas suas mãos, com programas e exemplos em português (digite s para sim e n para não). Para isso, você recebe:

**As peças principais**

- **[Motor de brinquedo](kit/motor.py)**: lê um texto, monta a tabela de pesos (quantas vezes uma palavra segue outra) e gera frases palavra por palavra.
- **[Solução com motor trocável](kit/troca_motor.py)**: separa pedidos de clientes por assunto com motores locais; o externo vem desligado e, quando falha, o local assume.
- **[Sua posição na escada](kit/posicao.py)**: faz nove perguntas e mostra seu degrau, quanto da IA está nas suas mãos, até onde subir e o próximo passo.
- **[Contador de repetições](kit/repeticoes.py)**: conta 12 temas, como controle e alinhamento, numa transcrição em inglês e acha a frase curta mais repetida em seguida.

**O que vem junto**

- **[A visão e as chamadas](VISAO.md)**: reúne a visão do INEMA, os argumentos do debate sobre controle da IA, a escada AL1 a AL6 e os limites do projeto.
- **[Contagem do debate](fonte/repeticoes.json)**: guarda quantas vezes cada tema apareceu na transcrição automática do debate, com as formas de cada palavra.
- **[Textos de exemplo](kit/textos/)**: traz um texto curto para treinar o motor e nove pedidos de clientes já separados por assunto, que você pode trocar.
- **[Playbook para construir do zero](PLAYBOOK.md)**: explica como refazer o kit desde a pasta vazia, com passos, comandos e um pedido pronto para colar na sua IA.
- **[Testes automáticos](kit/test_kit.py)**: confere, em 15 testes, o motor, a troca de motor, a posição na escada e os números da contagem.

---

## Instalação técnica

Pré-requisito: Python 3.10 ou mais novo. Nenhuma dependência, nenhum download de modelo.

## O kit em 3 minutos

```bash
cd kit
python3 -m unittest -v                                   # 15 testes, todos devem passar (motor, troca, posição, contagem)

# 1. Abrir o motor: um modelo de linguagem de brinquedo
python3 motor.py treinar textos/exemplo.txt pesos.json   # lê o texto e monta a tabela (os "pesos")
python3 motor.py olhar pesos.json controle               # o que o motor acha que vem depois de "controle"
python3 motor.py gerar pesos.json "quem" 12              # gera texto palavra por palavra

# 2. Solução sua, motor trocável
python3 troca_motor.py --todos "fui cobrado duas vezes"  # mesma tarefa com 3 motores; o externo vem desligado

# 3. Onde você está na escada
python3 posicao.py                                       # 9 perguntas s/n
python3 posicao.py snnnsnnnn --perfil empresa             # ou de uma vez; perfis: pessoa, empresa, governo

# 4. As palavras que mais se repetem (em qualquer transcrição sua)
python3 repeticoes.py minha-transcricao.txt
```

| Arquivo | O que mostra |
|---|---|
| `kit/motor.py` | Dentro de um modelo de linguagem: dados → tabela de pesos → escolha da próxima palavra |
| `kit/troca_motor.py` | A regra, os dados e o registro são seus; o motor é uma peça que se troca. Se o externo falha, o local assume |
| `kit/posicao.py` | Consumidor ou construtor, quanto da IA está nas suas mãos e em que degrau AL1–AL5 você opera e até onde subir (AL6 como próximo passo) |
| `kit/repeticoes.py` | Conta os temas que se repetem numa transcrição (controle, alinhamento, poder, corrida…) |

## A escada

AL1 a AL5 vêm do kit [Escada 2028](https://github.com/inematds/futuro2028). O AL6 é uma leitura do INEMA,
detalhada no kit [Controle AL6](https://github.com/inematds/controle-al6): a IA propõe melhorar o próprio
trabalho, mas mudar as regras fica fora do alcance dela.

## O que este projeto não diz

- Não afirma o que nenhuma empresa pretende: as frases do debate são argumentos de quem fala nele.
- Os 92% citados no debate valem só para um cenário específico, não para o fim da humanidade.
- O terminal sozinho não torna independente uma IA de terceiros. Só é independente o que roda com código, dados e
  motor seus.
- O motor do kit é de brinquedo: mostra as peças, não a escala de um modelo real.

## O processo, do início ao fim

1. 🧠 **Pedido**: o Nei pediu um projeto com a visão dele e as chamadas do vídeo de debate sobre controle e
   alinhamento, mais as repetições desses temas. A referência é a mesma do kit Controle AL6.
2. ⚙️ **Transcrição**: `inemavox/transcrever_v1.py --whisper-model large-v3`, pela fila de GPU (`fila-vaga gpu`).
   A transcrição fica fora do repositório.
3. ⚙️ **Contagem**: `python3 kit/repeticoes.py <transcrição> > fonte/repeticoes.json`. O teste
   `test_numeros_publicados_batem` trava os números que vão para o guia e o vídeo.
4. 🧠 **Visão e chamadas**: `VISAO.md`, com as travas (sem intenção atribuída, 92% só no cenário).
5. ⚙️ **Kit**: `kit/*.py` em Python puro; `cd kit && python3 -m unittest -v`.
6. 🤖 **Guia**: skill `projetos-landing-guia` → `guia/index.html` + `guia/en/` + `guia/es/`; trava
   `pronto-para-revisar.py`, revisor independente (PT) e uma conferência por idioma. Push → GitHub Pages (Actions).
7. 🤖 **Portal e PRO**: skill `atualiza-portal` (`publica.sh`) → card em `communityProjects`, quadro de projetos,
   inemabuscas e catálogo PRO.
8. 🤖 **Telegram**: skill `postar-telegram` → tópico no INEMA.IA CONCEITOS + MENU + bloco no INEMA.VIP 306.
9. ⚙️ **Vídeos**: `python3 ~/projetos/guia-videos/produzir.py um visao-al6` → bilhete na fila `guia-videos` do
   `continua`: explicativo 16:9 com o Nei falando a visão (avatar no estúdio HeyGen) + promocional 9:16, publicados no
   YouTube; `guia_videos.py vincular` e o timer `guia-videos` põem os vídeos no guia nos 3 idiomas.
