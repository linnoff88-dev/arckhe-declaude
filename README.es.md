# Declaude

[![Declaude: cambia de IA y sigue trabajando](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-declaude/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Los precios, las reglas y las cuentas de IA cambian sin pedirte opinión. Declaude es un kit gratuito para quienes trabajan con IA a diario y hoy dependen de una sola empresa. Te muestra en cuál de los 7 niveles te has quedado atascado y ejecuta una tarea pequeña con dos IA, simulando la caída de una para demostrar que la otra puede hacerse cargo. No se trata de dejar Claude, sino de aprovechar lo mejor de cada IA sin depender de ninguna. Requiere Python 3.9 o posterior. Para la misión real necesitas haber iniciado sesión en Claude Code y Codex.

## 📖 Guía de uso

Guía completa con el test de 7 preguntas **https://linnoff88-dev.github.io/arckhe-declaude/guia/es/** · Construir desde cero **[PLAYBOOK.es.md](PLAYBOOK.es.md)** · El texto que dio origen al proyecto **[MANIFESTO.es.md](MANIFESTO.es.md)**

## Pídele a tu IA que lo haga contigo

```
Lee el repositorio https://github.com/linnoff88-dev/arckhe-declaude (README y declaude.py). Explícame en lenguaje sencillo qué comprueba y qué no demuestra. No cambies nada todavía.
Cuando te dé el visto bueno:
1. Descarga el kit en una carpeta mía y ejecuta las pruebas.
2. Hazme las 7 preguntas de la evaluación, una por una, y dime en qué nivel me he quedado atascado y cuál es el siguiente paso.
3. Ejecuta la misión simulada y explícame cada nivel.
4. Comprueba si he iniciado sesión en Claude Code y Codex. Si es así, dime que la misión real consume 6 llamadas de mi cuota y ejecútala solo cuando te dé el visto bueno.
5. Ayúdame a elegir una tarea mía, pequeña y sin datos de clientes, para crearla en tarefas/ con la respuesta correcta, que yo comprobaré.
Agrega --lang es solo a los comandos de declaude.py. No apliques ninguna corrección sin mi aprobación y nunca publiques mis archivos.
```

## Qué incluye el kit

Este kit sirve para que tu trabajo continúe cuando cambies de IA, por elección o por necesidad. Para eso, recibes:

**Un programa (`declaude.py`) que hace 3 cosas**

| Componente | Para qué sirve | Comando |
|---|---|---|
| Niveles | Muestra los 7 niveles y la pregunta de cada uno | `niveis` |
| Evaluación | Hace las 7 preguntas, te dice dónde te has quedado atascado e indica el siguiente paso | `nota` |
| Misión | Ejecuta una tarea a lo largo de los 7 niveles, con tus IA o en modo simulado, y guarda un informe | `missao` |

**También incluye**

- **[Tres tareas listas para usar](tarefas/)**. La tienda de pasteles en portugués, inglés y español, con la respuesta correcta.
- **[Lista de IA](motores.json)**. Aquí puedes activar y desactivar los motores y cambiar su orden.
- **[Manifiesto](MANIFESTO.es.md)**. El texto que dio origen al proyecto.
- **[Playbook](PLAYBOOK.es.md)**. Cómo construir el programa desde cero.
- **[Informes de nuestras misiones](medicoes/)**. Las cinco ejecuciones reales, llamada por llamada.
- **[18 pruebas](testes/)**. Comprueban si el programa funciona en tu equipo.

## Los 7 niveles y los kits que te ayudan

| Nivel | Qué demuestra la misión | Kits gratuitos de ARCKHÉ AI |
|---|---|---|
| N1 Datos propios | La solicitud, los datos y las respuestas quedan en tus propios archivos | [plano-b-da-ia](https://github.com/linnoff88-dev/plano-b-da-ia), [protegendo-seus-repos](https://github.com/linnoff88-dev/protegendo-seus-repos) |
| N2 Interfaces independientes | El mismo comando llama a las dos IA | [opencode-distri](https://github.com/linnoff88-dev/opencode-distri), [sala-multiplayer](https://github.com/linnoff88-dev/sala-multiplayer) |
| N3 Inferencia diversificada | Las dos resuelven correctamente la misma tarea | [ia-com-rota-reserva](https://github.com/linnoff88-dev/ia-com-rota-reserva), [ia-privada-3-niveis](https://github.com/linnoff88-dev/ia-privada-3-niveis) |
| N4 Agentes propios | Las dos siguen el mismo archivo de instrucciones | [agente-claude-codex](https://github.com/linnoff88-dev/agente-claude-codex), [ia-mesmo-padrao](https://github.com/linnoff88-dev/ia-mesmo-padrao) |
| N5 Orquestación independiente | Una falla y la siguiente de la cola completa la tarea | [ia-com-rota-reserva](https://github.com/linnoff88-dev/ia-com-rota-reserva), [painel-agentes](https://github.com/linnoff88-dev/painel-agentes) |
| N6 Auditoría independiente | Otra IA aprueba la respuesta correcta y detecta el error introducido a propósito | [revisao-cruzada](https://github.com/linnoff88-dev/revisao-cruzada) |
| N7 Autocorrección supervisada | La corrección se prueba y queda pendiente de tu aprobación | [agente-que-aprende](https://github.com/linnoff88-dev/agente-que-aprende), [loop-r](https://github.com/linnoff88-dev/loop-r) |

---

## Instalación técnica

Solo requiere la biblioteca estándar de Python 3.9+. Se probó en Linux con Python 3.12 (24/12/2026). Queda pendiente probarlo en macOS y Windows.

```bash
git clone https://github.com/linnoff88-dev/arckhe-declaude
cd declaude
python3 -m unittest discover -s testes -p 'teste_*.py'
python3 declaude.py nota --lang es
python3 declaude.py missao --simulado --lang es
python3 declaude.py missao --lang es
```

| Comando | Qué hace | ¿Usa IA? |
|---|---|---|
| `python3 declaude.py niveis --lang es` | Muestra los 7 niveles | No |
| `python3 declaude.py nota --lang es` | Hace las 7 preguntas. Con `--respostas ssnnnnn` puedes responderlas directamente | No |
| `python3 declaude.py missao --simulado --lang es` | Recorre los niveles con respuestas preparadas | No |
| `python3 declaude.py missao --lang es` | Ejecuta la misión real con los motores activados | 6 llamadas con dos motores |
| `python3 declaude.py missao --derrubar codex --lang es` | Elige en qué IA se simula una caída | 6 llamadas con dos motores |

Todos aceptan `--lang en` y `--lang es`. La misión guarda las respuestas, `registro.jsonl`, `proposta.json` y `relatorio.json` en `minha-ia/<fecha>/` o en la carpeta indicada con `--saida <carpeta_nueva>`. El programa termina con código 0 si se demostraron los 7 niveles y con código 1 si quedó alguno por demostrar.

**Cambiar de IA.** Edita `motores.json`. Cada motor es un comando que recibe el texto por la entrada estándar y responde por la salida estándar. El orden del archivo determina el orden de la cola. El ejemplo `modelo-local` viene desactivado y queda fuera de las mediciones.

**Tu propia tarea.** Crea `tarefas/<nombre>/` con `pedido.md` (las instrucciones), `entrada.txt` (los datos) y `gabarito.json` (la respuesta correcta, con al menos un número). Ejecuta `python3 declaude.py missao --tarefa <nombre> --lang es`. La respuesta de la IA debe coincidir con la respuesta de referencia, así que elige tareas con un resultado exacto.

**Seguridad.** Cada IA se ejecuta en una carpeta temporal vacía. Claude se ejecuta sin herramientas y Codex en modo de solo lectura, que limita la escritura, pero permite leer el disco. El programa quita del entorno las claves de API que figuran en `motores.json` para usar la sesión de la suscripción. La solicitud, los datos y las respuestas de la tarea se envían a las empresas que ofrecen esas IA. Revisa el contrato antes de usar datos de clientes.

## Qué se midió

El 24/12/2026 se ejecutaron 5 misiones reales (4 en portugués y 1 en inglés) con Claude Code 2.1.358 y Codex CLI 0.179.0 mediante la suscripción. Las 5 demostraron los 7 niveles. En total hubo 30 llamadas, de 3,3 a 9,0 segundos cada una. Codex se encargó de verificar las respuestas en las 5 misiones. Evaluar a Claude en ese papel queda pendiente. Los cinco informes están en [`medicoes/`](medicoes/). La tarea era sencilla y la muestra es pequeña. Los resultados demuestran que el cambio de IA funciona en esta tarea y no permiten determinar cuál es mejor.

## El proceso, de principio a fin

| Paso | Qué hacer | Comando | Quién |
|---|---|---|---|
| 1 | Ver en qué nivel te has quedado atascado | `python3 declaude.py nota --lang es` | 🧠 Tú |
| 2 | Recorrer los niveles sin gastar nada | `python3 declaude.py missao --simulado --lang es` | ⚙️ Programa |
| 3 | Ejecutar la misión con dos IA | `python3 declaude.py missao --lang es` | ⚙️ Programa + 🤖 IA |
| 4 | Decidir si apruebas la corrección | Responder s o n en pantalla | 🧠 Tú |
| 5 | Alcanzar el siguiente nivel | El kit que te indicó la evaluación | 🧠 Tú + 🤖 IA |
| 6 | Crear tu propia tarea y repetirla cada mes | `python3 declaude.py missao --tarefa <nombre> --lang es` | 🧠 Tú |

## Sobre el nombre

Hay otros proyectos llamados Declaude, algunos creados para dejar de usar Claude. Este proyecto es de ARCKHÉ AI, mantiene Claude como una de las opciones y no tiene relación con esos proyectos, con Anthropic ni con OpenAI. Nada de lo que incluye el kit elude bloqueos, límites ni reglas de las cuentas.

Licencia MIT.