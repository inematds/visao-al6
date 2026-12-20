# A visão: quem só consome IA é controlado por ela

> Visão do Nei Maldaner (INEMA), 20/12/2026. AL6 é uma leitura do INEMA, não um padrão oficial.
> As frases de impacto abaixo resumem os argumentos de um vídeo de debate público sobre IA. Elas são
> argumentos de quem fala nele, não fatos comprovados, e não dizem o que nenhuma empresa pretende.

## 1. As chamadas que o debate repete

1. **"Alinhamento sem controle."** O debate acusa o setor de trocar a palavra *controle* por *alinhamento*. Alinhar
   é ensinar a IA a querer o certo. Controlar é garantir que ela para quando alguém manda parar.
2. **"Alinhamento virou slogan."** Para quem fala no vídeo, a palavra é dita tanto que parece campanha: num trecho,
   pessoas diferentes dizem "alinhamento" oito vezes seguidas, em menos de cinco segundos.
3. **"O controle se perde antes do lançamento."** A hipótese: o risco maior não está no produto que chega ao
   público. Está no primeiro contato da IA mais capaz com as pessoas, ainda dentro do laboratório.
4. **"Duas corridas, não uma."** Uma é pela liderança, e se ganha com **ferramentas controláveis**. A outra é para
   ser o primeiro a lançar uma superinteligência, e quem fala no vídeo a chama de corrida suicida: estaríamos
   mais perto de construí-la do que de saber controlá-la.
5. **"Mesmo a IA obediente pode dar errado."** Três caminhos: um governo que vigia todo mundo, um grupo que usa a
   IA para causar dano, ou pessoas que delegam tanto que perdem influência aos poucos.
6. **"Um cálculo, um cenário."** O vídeo cita um estudo que estimou 92% de chance de perda de controle **num cenário
   específico**. Não é a probabilidade de a humanidade acabar.
7. **"Ferramenta controlável, não deus digital."** A saída defendida é construir ferramentas que a gente controla, em
   vez de uma máquina que decide por todos.

## 2. As palavras que mais voltam

Contagem automática na transcrição do vídeo (Whisper large-v3, 4.139 palavras, ~20 min, em inglês). Cada tema
junta as variações da palavra. Script: `kit/repeticoes.py`; resultado: `fonte/repeticoes.json`.

| Tema | Vezes | Palavras contadas |
|---|---:|---|
| humanos / humanidade | 24 | human, humans, humanity |
| **controle** | **22** | control, controllable, controlled, controls |
| **alinhamento** | **17** | alignment, aligned (8 delas seguidas, numa montagem) |
| China | 17 | china |
| regulação / regra | 11 | regulation, regulate, laws, rules |
| superinteligência | 10 | superintelligence |
| perder / perda | 9 | lost, lose, loss, losing |
| corrida | 8 | race |
| segurança | 5 | safe, safety, unsafe |
| risco / perigo | 5 | risk, risky, dangerous |
| governo | 3 | government |

Também aparecem "obediente" (3 vezes), "ferramentas controláveis" (2) e "deus" (5, com "deus digital" e
"deus-máquina"). Controle e alinhamento, juntos, aparecem 39 vezes: quase uma a cada 30 segundos.

## 3. A visão do Nei: por que o terminal

Se toda a IA que você usa mora numa plataforma, quem decide o que ela pode fazer é a plataforma. O debate
sobre alinhamento mostra o tamanho do risco: as regras de uma IA cada vez mais capaz estão nas mãos de
poucos, e nem eles garantem que conseguem pará-la. Esperar que alguém alinhe por nós é um risco grande demais.

A resposta prática não é parar de usar IA. É deixar de ser só consumidor:

- **Dominar o terminal** é poder rodar, ler e mudar um programa seu, em vez de só clicar no que a plataforma deixa.
- **Entender o motor** é saber o que tem dentro: dados, pesos e a escolha da próxima palavra. Quem entende o motor
  consegue trocá-lo, testá-lo e decidir onde ele roda.
- **Construir soluções independentes**, e quando for preciso **isoladas**: código, dados e regras em arquivos seus,
  com um motor reserva local se a plataforma sair do ar ou mudar a regra.

Quem só consome a ferramenta aceita a regra de quem a controla. Quem constrói decide as próprias regras.

## 4. O diferencial: empresas e governos

Nos próximos anos, toda empresa e todo governo vão ter de responder a três perguntas:
1. Que parte da nossa IA é nossa e que parte é aluguel?
2. Se o fornecedor mudar a regra, o preço ou sair do ar, o que continua funcionando?
3. Quem muda as regras e as permissões da IA, e quem consegue pará-la?

Quem domina o motor sabe responder, e consegue ajudar outros a se posicionar. É esse o trabalho da escada INEMA.

## 5. A escada: do AL1 ao AL5, e o AL6 em 2027

| Degrau | O que é | Fonte |
|---|---|---|
| AL1 | Manual: você faz tudo à mão | kit futuro2028 |
| AL2 | Assistido: a IA ao lado, você decide cada passo | kit futuro2028 |
| AL3 | Autônomo com controle: a IA faz, você aprova antes de valer | kit futuro2028 |
| AL4 | Verificação: a IA faz e entrega, você confere | kit futuro2028 |
| AL5 | Autônomo total: a IA opera e te chama nas exceções | kit futuro2028 |
| **AL6** | A IA propõe melhorar o próprio trabalho; **mudar as regras fica fora do alcance dela** | leitura INEMA, kit controle-al6 |

Subir de degrau sem entender o motor é delegar o controle. Subir entendendo o motor é aumentar o alcance e
manter a decisão. Em 2027 o trabalho evolui para o AL6, e o AL6 só é seguro para quem tem as regras nas mãos.

## Travas (o que este projeto não diz)

- Não afirma o que nenhuma empresa pretende. As frases do debate são argumentos de quem fala no vídeo.
- Os 92% valem só para o cenário específico do estudo citado.
- A perda de controle de uma IA em laboratório é uma hipótese em debate, não um fato.
- O terminal sozinho não torna independente uma IA de terceiros. Só é independente o que roda com código, dados e
  motor seus.
- O kit é didático. O motor de brinquedo mostra as peças de um modelo de linguagem, não a escala de um modelo real.
