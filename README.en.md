# Visão AL6 — If you only consume AI, it controls you

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Visão AL6: Don’t just consume AI](guia/assets/banner-en.jpg)](https://inematds.github.io/visao-al6/guia/en/)

## What it is

You use AI every day, but someone else sets its rules. The platform decides what it can do, and the
alignment debate shows that even the people building it can’t guarantee they can stop it. This project combines
**Nei Maldaner’s (INEMA) perspective** on the issue with a **command-line kit** that lets you look inside an AI engine,
build your own solution with a swappable engine, and find out where you (or your company or government agency) stand
on the **AL1 → AL6** ladder. Everything runs on your computer with Python 3.10+, with no internet connection, login, or calls to external services.

- **The perspective, the hooks, and the most frequently repeated words in the debate:** [VISAO.md](VISAO.md) (in Portuguese)
- **The kit:** the [`kit/`](kit/) folder (download the entire repository because one test checks the numbers in `fonte/`)

## 📖 User guide

Full guide (landing page and step-by-step instructions) at **https://inematds.github.io/visao-al6/guia/en/**

## Prompt to paste into your AI

The full prompt, with a copy button, is in the guide’s “In practice” section.

## How much it costs

The guide and the kit are free, and the programs run on your computer with no usage fees. The easiest way is to paste a request into Claude Code or Codex, which come with a Claude or ChatGPT subscription; check the price on the official site. From the terminal, you can use it without a subscription.

- **🧠 AI:** Claude Code or Codex reads the kit, explains the parts, runs the commands with your permission, and comments on the result. This uses up your plan's limit.
- **⚙️ Software, no AI:** Toy engine, engine swap, nine ladder questions, word counter, and tests. All in Python, with no internet, no account, and no AI usage.

## What’s in the kit

This kit helps you see how AI works on the inside, try out a swappable engine, and find out how much control you have over your AI, with programs and examples in Portuguese (type s for yes and n for no). Here’s what you get:

**The main parts**

- **[Toy engine](kit/motor.py)**: reads a text, builds the table of weights (how often one word follows another), and generates sentences word by word.
- **[Solution with a swappable engine](kit/troca_motor.py)**: sorts customer requests by topic using local engines; the external engine is off by default and, when it fails, the local engine takes over.
- **[Your place on the ladder](kit/posicao.py)**: asks nine questions and shows your rung, how much control you have over your AI, how far you can climb, and your next step.
- **[Repetition counter](kit/repeticoes.py)**: counts 12 themes, such as control and alignment, in an English transcript and finds the short phrase repeated most often back to back.

**What else is included**

- **[The perspective and the key points (in Portuguese)](VISAO.md)**: brings together INEMA’s perspective, the arguments from the debate about who controls AI, the AL1 to AL6 ladder, and the project’s limits.
- **[Debate count](fonte/repeticoes.json)**: records how many times each theme came up in the automatic transcript of the debate, along with the forms of each word.
- **[Sample texts](kit/textos/)**: includes a short text for training the engine and nine customer requests already sorted by topic, which you can swap out.
- **[Playbook for building from scratch (in Portuguese)](PLAYBOOK.md)**: explains how to rebuild the kit from an empty folder, with steps, commands, and a ready-made prompt to paste into your AI.
- **[Automated tests](kit/test_kit.py)**: checks, in 15 tests, the engine, the engine swap, your place on the ladder, and the numbers in the count.

---

## Technical setup

Requires Python 3.10 or later. No dependencies or model downloads.

## The kit in 3 minutes

```bash
cd kit
python3 -m unittest -v                                   # All 15 tests should pass (engine, swapping, position, counting)

# 1. Look inside the engine: a toy language model
python3 motor.py treinar textos/exemplo.txt pesos.json   # reads the text and builds the table (the "weights")
python3 motor.py olhar pesos.json controle               # shows what the engine thinks comes after "controle"
python3 motor.py gerar pesos.json "quem" 12              # generates text one word at a time

# 2. Your own solution with a swappable engine
python3 troca_motor.py --todos "fui cobrado duas vezes"  # same task with 3 engines, with the external engine disabled by default

# 3. Find your place on the ladder
python3 posicao.py                                       # 9 yes/no questions
python3 posicao.py snnnsnnnn --perfil empresa             # or answer all at once using one of these profiles: pessoa, empresa, governo

# 4. Find the most frequently repeated words in any transcript of your own
python3 repeticoes.py minha-transcricao.txt
```

| File | What it shows |
|---|---|
| `kit/motor.py` | Inside a language model: data → weight table → next-word selection |
| `kit/troca_motor.py` | You own the rule, the data, and the log, and you can swap out the engine. If the external engine fails, the local one takes over |
| `kit/posicao.py` | Whether you’re a consumer or a builder, how much control you have over the AI, and which rung of AL1–AL5 you operate on and how far you can safely climb (AL6 as the next step) |
| `kit/repeticoes.py` | Counts recurring themes in a transcript (control, alignment, power, the race…) |

## The ladder

AL1 through AL5 come from the [Escada 2028](https://github.com/inematds/futuro2028) kit. AL6 is INEMA’s interpretation,
explained in the [Controle AL6](https://github.com/inematds/controle-al6) kit. The AI can suggest improvements to its own
work. Only people can change the rules.

## What this project doesn’t claim

- The project makes no claims about any company’s intentions. The statements from the debate are the speakers’ arguments.
- The 92% cited in the debate applies only to a specific scenario and gives no estimate for human extinction.
- Using a terminal alone gives you no independence from a third-party AI. Independence requires running your own code,
  data, and engine.
- The kit’s toy engine shows how the pieces fit together on a smaller scale than a real model.

## The process from start to finish

1. 🧠 **Request**. Nei asked for a project that captures his perspective, the hooks from the debate video on control and
   alignment, and how often those themes recur. It uses the same reference as the Controle AL6 kit.
2. ⚙️ **Transcription**. Run `inemavox/transcrever_v1.py --whisper-model large-v3` through the GPU queue (`fila-vaga gpu`).
   Keep the transcript outside the repository.
3. ⚙️ **Counting**. Run `python3 kit/repeticoes.py <transcrição> > fonte/repeticoes.json`. The
   `test_numeros_publicados_batem` test verifies the numbers used in the guide and video.
4. 🧠 **Perspective and hooks**. `VISAO.md` avoids attributing intent and keeps the 92% tied to its specific scenario.
5. ⚙️ **Kit**. `kit/*.py` uses pure Python. Run `cd kit && python3 -m unittest -v`.
6. 🤖 **Guide**: `projetos-landing-guia` skill → `guia/index.html` + `guia/en/` + `guia/es/`; the
   `pronto-para-revisar.py` gate, an independent review in Portuguese (PT), and one check per language. Push → GitHub Pages (Actions).
7. 🤖 **Portal and PRO**: `atualiza-portal` skill (`publica.sh`) → card in `communityProjects`, project board,
   inemabuscas, and PRO catalog.
8. 🤖 **Telegram**: `postar-telegram` skill → topic in INEMA.IA CONCEITOS + MENU + block in INEMA.VIP 306.
9. ⚙️ **Videos**: `python3 ~/projetos/guia-videos/produzir.py um visao-al6` → job in the `guia-videos` queue in
   `continua`: a 16:9 explainer with Nei presenting the vision (avatar in HeyGen Studio) + a 9:16 promo, both published on
   YouTube. `guia_videos.py vincular` and the `guia-videos` timer add the videos to the guide in all three languages.
