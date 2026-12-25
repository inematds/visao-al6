# Visão AL6 — quien solo consume IA es controlado por ella

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Visão AL6: no te limites a consumir IA](guia/assets/banner-es.jpg)](https://inematds.github.io/visao-al6/guia/es/)

## Qué es

Usas IA todos los días, pero las reglas las pone alguien más: la plataforma decide qué puede hacer, y el
debate sobre alineación muestra que ni siquiera quienes la construyen pueden garantizar que logren detenerla.
Este proyecto reúne la **visión de Nei Maldaner (INEMA)** sobre el tema y un **kit de terminal** para que abras
el motor de la IA, armes tu propia solución con un motor intercambiable y descubras en qué escalón de la
escalera **AL1 → AL6** estás tú (o tu empresa, o tu organismo público). Todo se ejecuta en tu computadora
con Python 3.10+, sin internet, sin iniciar sesión y sin llamar a servicios externos.

- **La visión, las frases clave y las palabras que más se repiten en el debate:** [VISAO.md](VISAO.md) (en portugués)
- **El kit:** carpeta [`kit/`](kit/) (descarga el repositorio completo: una prueba verifica las cifras de `fonte/`)

## 📖 Guía de uso

Guía completa (página de inicio + paso a paso): **https://inematds.github.io/visao-al6/guia/es/**

## Instrucciones para pegar en tu IA

Las instrucciones completas, con un botón para copiarlas, están en la sección "En la práctica" de la guía.

## Cuánto cuesta

La guía y el kit son gratuitos y los programas se ejecutan en tu computadora sin cobro por uso. En la forma más fácil, pegas una solicitud en Claude Code o en Codex, que vienen con la suscripción de Claude o de ChatGPT; revisa el precio en el sitio oficial. Desde la terminal, puedes usarlo sin suscripción.

- **🧠 IA:** Claude Code o Codex lee el kit, explica las piezas, ejecuta los comandos con tu permiso y comenta el resultado. Esto consume el límite de tu plan.
- **⚙️ Programa, sin IA:** Motor de juguete, cambio de motor, nueve preguntas de la escalera, contador de palabras y pruebas. Todo en Python, sin internet, sin cuenta y sin gastar IA.

## Qué incluye el kit

Este kit te ayuda a ver cómo funciona la IA por dentro, probar un motor intercambiable y saber cuánto control tienes sobre tu IA, con programas y ejemplos en portugués (escribes s para sí y n para no). Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Motor de juguete](kit/motor.py)**: lee un texto, arma la tabla de pesos (cuántas veces una palabra sigue a otra) y genera frases palabra por palabra.
- **[Solución con motor intercambiable](kit/troca_motor.py)**: clasifica solicitudes de clientes por tema con motores locales; el externo viene desactivado y, cuando falla, el local toma el relevo.
- **[Tu posición en la escalera](kit/posicao.py)**: hace nueve preguntas y te muestra tu escalón, cuánto control tienes sobre tu IA, hasta dónde puedes subir y el siguiente paso.
- **[Contador de repeticiones](kit/repeticoes.py)**: cuenta 12 temas, como control y alineación, en una transcripción en inglés y encuentra la frase corta que más se repite de forma consecutiva.

**Qué más incluye**

- **[La visión y los puntos clave (en portugués)](VISAO.md)**: reúne la visión de INEMA, los argumentos del debate sobre el control de la IA, la escalera de AL1 a AL6 y los límites del proyecto.
- **[Recuento del debate](fonte/repeticoes.json)**: guarda cuántas veces apareció cada tema en la transcripción automática del debate, con las formas de cada palabra.
- **[Textos de ejemplo](kit/textos/)**: trae un texto corto para entrenar el motor y nueve solicitudes de clientes ya clasificadas por tema, que puedes cambiar.
- **[Playbook para construir desde cero (en portugués)](PLAYBOOK.md)**: explica cómo rehacer el kit desde una carpeta vacía, con pasos, comandos y una instrucción lista para pegar en tu IA.
- **[Pruebas automáticas](kit/test_kit.py)**: verifica, en 15 pruebas, el motor, el cambio de motor, la posición en la escalera y los números del recuento.

---

## Instalación técnica

Requisito previo: Python 3.10 o posterior. Sin dependencias ni descargas de modelos.

## El kit en 3 minutos

```bash
cd kit
python3 -m unittest -v                                   # 15 pruebas, todas deben pasar (motor, cambio, posición, conteo)

# 1. Abrir el motor: un modelo de lenguaje de juguete
python3 motor.py treinar textos/exemplo.txt pesos.json   # lee el texto y arma la tabla (los "pesos")
python3 motor.py olhar pesos.json controle               # lo que el motor cree que viene después de "controle"
python3 motor.py gerar pesos.json "quem" 12              # genera texto palabra por palabra

# 2. Tu propia solución, con motor intercambiable
python3 troca_motor.py --todos "fui cobrado duas vezes"  # la misma tarea con 3 motores; el externo viene desactivado

# 3. En qué escalón estás
python3 posicao.py                                       # 9 preguntas de sí/no
python3 posicao.py snnnsnnnn --perfil empresa             # o todas de una vez; perfiles: pessoa, empresa, governo

# 4. Las palabras que más se repiten (en cualquier transcripción tuya)
python3 repeticoes.py minha-transcricao.txt
```

| Archivo | Qué muestra |
|---|---|
| `kit/motor.py` | Dentro de un modelo de lenguaje: datos → tabla de pesos → elección de la siguiente palabra |
| `kit/troca_motor.py` | La regla, los datos y el registro son tuyos; el motor es una pieza intercambiable. Si el externo falla, el local toma el relevo |
| `kit/posicao.py` | Si eres consumidor o constructor, qué tanto control tienes sobre la IA y en qué escalón AL1–AL5 operas y hasta dónde subir con seguridad (AL6 como siguiente paso) |
| `kit/repeticoes.py` | Cuenta los temas que se repiten en una transcripción (control, alineación, poder, carrera…) |

## La escalera

Los niveles AL1 a AL5 vienen del kit [Escada 2028](https://github.com/inematds/futuro2028). El nivel AL6 es una
interpretación de INEMA, detallada en el kit [Controle AL6](https://github.com/inematds/controle-al6): la IA
propone mejoras para su propio trabajo, pero cambiar las reglas queda fuera de su alcance.

## Lo que este proyecto no dice

- No atribuye intenciones a ninguna empresa: las frases del debate son argumentos de quienes participan en él.
- El 92% citado en el debate solo aplica a un escenario específico, no al fin de la humanidad.
- La terminal por sí sola no vuelve independiente a una IA de terceros. Solo es independiente lo que se ejecuta con código, datos y
  motor propios.
- El motor del kit es de juguete: muestra las piezas, no la escala de un modelo real.

## El proceso, de principio a fin

1. 🧠 **Pedido**: Nei pidió un proyecto con su visión, las frases clave del video del debate sobre control y
   alineación, y un conteo de las veces que se repiten esos temas. La referencia es la misma que la del kit Controle AL6.
2. ⚙️ **Transcripción**: `inemavox/transcrever_v1.py --whisper-model large-v3`, mediante la cola de GPU (`fila-vaga gpu`).
   La transcripción queda fuera del repositorio.
3. ⚙️ **Conteo**: `python3 kit/repeticoes.py <transcrição> > fonte/repeticoes.json`. La prueba
   `test_numeros_publicados_batem` verifica las cifras que se publican en la guía y en el video.
4. 🧠 **Visión y frases clave**: `VISAO.md`, con los límites del análisis (sin atribuir intenciones, 92% solo en ese escenario).
5. ⚙️ **Kit**: `kit/*.py` en Python puro; `cd kit && python3 -m unittest -v`.
6. 🤖 **Guía**: skill `projetos-landing-guia` → `guia/index.html` + `guia/en/` + `guia/es/`; control
   `pronto-para-revisar.py`, revisor independiente (PT) y una verificación por idioma. Push → GitHub Pages (Actions).
7. 🤖 **Portal y PRO**: skill `atualiza-portal` (`publica.sh`) → tarjeta en `communityProjects`, tablero de proyectos,
   inemabuscas y catálogo PRO.
8. 🤖 **Telegram**: skill `postar-telegram` → tema en INEMA.IA CONCEITOS + MENÚ + bloque en INEMA.VIP 306.
9. ⚙️ **Videos**: `python3 ~/projetos/guia-videos/produzir.py um visao-al6` → nota en la cola `guia-videos` de
   `continua`: video explicativo 16:9 con Nei hablando sobre la visión (avatar en el estudio de HeyGen) + video promocional 9:16, publicados en
   YouTube; `guia_videos.py vincular` y el temporizador `guia-videos` agregan los videos a la guía en los 3 idiomas.
