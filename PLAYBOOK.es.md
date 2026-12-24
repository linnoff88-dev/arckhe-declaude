# Playbook: construye Declaude desde una carpeta vacía

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)** · [README](README.es.md) · [Guía](https://linnoff88-dev.github.io/arckhe-declaude/guia/es/)

## Lo que vas a construir

Un programa que asigna la misma tarea a dos IA, interrumpe una a mitad del proceso, pone a la otra a revisar y solo aplica una corrección con tu visto bueno. Al final, indica cuáles de los 7 niveles de independencia se demostraron.

```mermaid
flowchart TD
    A[Tarea en tus propios archivos] --> B[Una función llama a cualquier IA]
    B --> C[IA 1]
    B --> D[IA 2]
    C --> E{¿Coincide con la respuesta correcta?}
    D --> E
    E --> F[La IA 1 se cae: la cola pasa a la IA 2]
    F --> G[Error deliberado: la otra IA debe detectarlo]
    G --> H[Corrección propuesta y probada]
    H --> I{¿Das tu visto bueno?}
    I --> J[Corrección aplicada]
```

## Antes de empezar

- Python 3.9 o posterior. Probado en Linux con Python 3.12 el 24/12/2026.
- Claude Code y Codex instalados y con sesión iniciada. Cada uno requiere un plan de su empresa. Consulta el precio en su sitio web.
- Si no tienes las dos IA, puedes llegar hasta el paso 4. En el paso 3, copia `declaude.py` del repositorio en vez de pedírselo a la IA. En el paso 4, copia el archivo de pruebas. Las pruebas usan motores simulados y no llaman a ninguna IA. Solo queda fuera el paso 5.

## El árbol final

```
declaude/
├── declaude.py        el programa: niveis, nota y missao
├── motores.json       la lista de IA, en el orden de la fila
├── niveis.json        los 7 niveles: nombre, pregunta, próximo paso y kits
├── tarefas/tienda/    pedido.md, entrada.txt y gabarito.json (loja en portugués, shop en inglés)
└── testes/teste_declaude.py
```

## Paso 1: la tarea con una respuesta correcta (🧠 tú)

Para saber si la segunda IA sirve, necesitas guardar una respuesta correcta. Crea la carpeta y escribe los tres archivos con las instrucciones, los datos y la respuesta esperada.

```bash
mkdir -p declaude/tarefas declaude/testes && cd declaude
```

Copia la carpeta [`tarefas/`](tarefas/) completa: tienda es la tarea en español, y las pruebas también usan loja (portugués) y shop (inglés). En tu tarea, incluye casos que puedan provocar errores. En la tienda, una clienta cambia su pedido y otra lo cancela.

Comprobación: `python3 -c "import json;print(json.load(open('tarefas/loja/gabarito.json'))['total_geral'])"` → `350`

## Paso 2: la lista de IA (🧠 tú)

Crea `motores.json`. Cada IA se ejecuta mediante un comando que lee la solicitud de la entrada estándar y escribe la respuesta en la salida estándar.

```json
{
  "claude": {
    "ativo": true,
    "comando": ["claude", "-p", "--safe-mode", "--tools", "", "--no-session-persistence"],
    "remover_env": ["ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN"]
  },
  "codex": {
    "ativo": true,
    "comando": ["codex", "exec", "-s", "read-only", "--skip-git-repo-check", "--ephemeral", "-"],
    "remover_env": ["OPENAI_API_KEY", "CODEX_API_KEY"]
  }
}
```

`remover_env` elimina las claves de API del entorno para que la prueba use la suscripción. La versión del repositorio elimina algunas más.

Comprobación: `python3 -m json.tool motores.json` muestra el archivo sin errores. Si tienes Claude Code, ejecuta `echo "Responde solo: ok" | claude -p --safe-mode --tools ""` → `ok`

## Paso 3: el programa (🤖 Claude Code o Codex)

Copia también [`niveis.json`](niveis.json). Luego pega esta solicitud:

```
Crea declaude.py usando solo la biblioteca estándar de Python 3.9, con los comandos niveis, nota y missao.
- nota: 7 preguntas de sí o no, leídas de niveis.json. El nivel es el número de respuestas afirmativas consecutivas desde la primera pregunta.
- missao: copia la tarea a una carpeta nueva y guarda allí cada respuesta y un registro.jsonl.
- Usa una sola función para llamar a cualquier IA de motores.json. Envía la solicitud por la entrada estándar, aplica un límite de tiempo, usa una carpeta temporal vacía y excluye las variables de remover_env.
- N3: todas las IA hacen la tarea. Compara el JSON con la respuesta esperada sin preguntarle a una IA si es correcto.
- N5: omite la primera IA de la cola (o la indicada con --derrubar) y pasa la solicitud a la siguiente.
- N6: una IA distinta de la que escribió la respuesta revisa dos listas, la correcta y otra con un error deliberado. La revisión solo cuenta si aprueba la correcta y rechaza la errónea.
- N7: la IA propone la corrección, el programa la compara con la respuesta esperada y guarda proposta.json. Solo guarda resultado-final.json después de que yo dé mi visto bueno.
- --simulado usa respuestas preparadas, lo indica en pantalla y guarda provado = false en el informe.
- Al final, guarda relatorio.json con los 7 niveles y las llamadas. Acepta también --tarefa, --saida, --motores, --limite (segundos por llamada) y --lang pt, en o es.
Nunca sobrescribas una carpeta que ya exista.
```

Compáralo con el archivo [`declaude.py`](declaude.py) del repositorio. Si no tienes una IA para construir el programa, copia ese archivo.

Comprobación: `python3 declaude.py missao --simulado` → `Caminho simulado: 7 de 7 níveis percorridos, nenhum provado` (Ejecución simulada: 7 de 7 niveles recorridos, ninguno demostrado)

## Paso 4: las pruebas (🤖 Claude Code o Codex)

```
Crea testes/teste_declaude.py con unittest. Usa motores simulados (pequeños programas en Python), sin llamar a ninguna IA.
Cubre estos casos: dos motores que funcionan demuestran los 7 niveles; un motor averiado hace fallar N3 y N5; una respuesta incorrecta no pasa;
una IA revisora que aprueba todo falla en N6; sin mi visto bueno no se crea resultado-final.json; la clave de API se elimina del entorno.
```

Comprobación: `python3 -m unittest discover -s testes -p 'teste_*.py'` → `OK` (18 pruebas en la versión del repositorio)

## Paso 5: la misión real (⚙️ programa + 🤖 IA)

```bash
python3 declaude.py missao
python3 declaude.py missao --derrubar codex
```

Con dos IA, cada misión consume 6 llamadas de tu cuota.

Comprobación: la última línea en pantalla dice `Provado nesta missão: N de 7` (Demostrados en esta misión: N de 7) y la carpeta nueva contiene `relatorio.json`. Si el resultado es menor que 7, la línea con `[ ]` indica qué faltó.

## Repite la misión cada mes

El kit solo se ejecuta cuando lo llamas. Repite la misión una vez al mes y cada vez que cambies de plan, de modelo o de regla. Los resultados anteriores se guardan en `minha-ia/`.

## Si algo falla

| Lo que aparece | Qué hacer |
|---|---|
| `programa não encontrado neste computador` (programa no encontrado en este equipo) | instala la IA o desactívala en `motores.json` |
| `saiu com código 1` (terminó con código 1) | ejecuta solo el comando de la IA en la terminal. El problema suele ser el inicio de sesión o el límite del plan |
| `passou de 180 s` (superó los 180 s) | aumenta el límite con `--limite 400` |
| `errado` (incorrecto) en una IA | abre `tarefa-<IA>.txt` en la carpeta de la misión y compáralo con la respuesta esperada |
| `não serviu de conferente` (no sirvió para la revisión) | cambia el orden en `motores.json` o aclara las reglas en `pedido.md` |

## Próximos pasos

1. Crea `tarefas/<nombre>/` con una tarea propia que no incluya datos de clientes y ejecútala con `--tarefa <nombre>`.
2. Añade una tercera IA en `motores.json`.
3. Ejecuta `python3 declaude.py nota` y sigue el kit que te indique.