# Playbook: Build Declaude from an empty folder

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)** · [README](README.en.md) · [Guide](https://linnoff88-dev.github.io/arckhe-declaude/guia/en/)

## What you’ll build

A program that gives the same task to two AIs, takes one offline midway through, has the other check the work, and applies a fix only with your approval. At the end, it reports which of the 7 levels of independence it proved.

```mermaid
flowchart TD
    A[Task in your own files] --> B[One function calls any AI]
    B --> C[AI 1]
    B --> D[AI 2]
    C --> E{Matches the correct answer?}
    D --> E
    E --> F[AI 1 goes down: the queue moves on to AI 2]
    F --> G[Planted error: the other AI must catch it]
    G --> H[Fix proposed and tested]
    H --> I{Do you approve?}
    I --> J[Fix applied]
```

## Before you start

- Python 3.9 or later. Tested on Linux with Python 3.12 on December 24, 2026.
- Claude Code and Codex installed and signed in. Each requires a plan from its provider. Check pricing on the provider’s website.
- You can complete steps 1 through 4 without both AIs. In step 3, copy `declaude.py` from the repository. In step 4, copy the test file. The tests use mock engines and make no AI calls. Step 5 requires both AIs.

## The final directory tree

```
declaude/
├── declaude.py        the program: niveis, nota and missao
├── motores.json       the list of AIs, in queue order
├── niveis.json        the 7 levels: name, question, next step and kits
├── tarefas/shop/      pedido.md, entrada.txt and gabarito.json (loja in Portuguese, tienda in Spanish)
└── testes/teste_declaude.py
```

## Step 1: The task with a known answer (🧠 you)

You need a saved correct answer to tell whether the second AI can do the job. Create the folder and write the three files that hold the instructions, the data, and the answer key.

```bash
mkdir -p declaude/tarefas declaude/testes && cd declaude
```

Copy the whole [`tarefas/`](tarefas/) folder: shop is the task in English, and the tests also use loja (Portuguese) and tienda (Spanish). In your own task, include realistic pitfalls. In the shop, one customer changes her order and another cancels hers.

Check that `python3 -c "import json;print(json.load(open('tarefas/loja/gabarito.json'))['total_geral'])"` returns `350`.

## Step 2: The list of AIs (🧠 you)

Create `motores.json`. Each AI is represented by a command that reads the prompt from standard input and writes the response to standard output.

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

`remover_env` removes API keys from the environment so the test uses your subscription. The repository version removes a few more.

Check that `python3 -m json.tool motores.json` displays the file without errors. If you have Claude Code, `echo "Reply with only: ok" | claude -p --safe-mode --tools ""` should return `ok`.

## Step 3: The program (🤖 Claude Code or Codex)

Copy [`niveis.json`](niveis.json) too. Then paste this prompt.

```
Create declaude.py using only the Python 3.9 standard library, with the commands niveis, nota, and missao.
- nota: Ask 7 yes-or-no questions from niveis.json. The level is the number of consecutive yes answers starting with the first question.
- missao: Copy the task to a new folder and save each response and a registro.jsonl file there.
- Use one function to call any AI in motores.json. Pass the prompt through standard input, enforce a timeout, run in an empty temporary folder, and exclude the variables listed in remover_env.
- N3: Have all AIs do the task. Compare the JSON directly with the answer key without asking an AI to judge it.
- N5: Skip the first AI in the queue (or the one specified by --derrubar) and pass the prompt to the next one.
- N6: Have an AI other than the author check two lists, the correct one and one with a planted error. The check passes only if it approves the correct list and rejects the incorrect one.
- N7: Have the AI propose a fix. Have the program compare it with the answer key and save proposta.json. Write resultado-final.json only after I say yes.
- --simulado uses canned responses, says so on screen, and records provado = false in the report.
- At the end, save relatorio.json with all 7 levels and the calls. Also accept --tarefa, --saida, --motores, --limite (seconds per call), and --lang pt, en, or es.
Never overwrite an existing folder.
```

Compare your version with [`declaude.py`](declaude.py) in the repository. If you’re building without AI, copy that file.

Check that `python3 declaude.py missao --simulado` displays `Caminho simulado: 7 de 7 níveis percorridos, nenhum provado` (Simulation: 7 of 7 levels completed, none proved).

## Step 4: The tests (🤖 Claude Code or Codex)

```
Create testes/teste_declaude.py with unittest. Use mock engines (small Python programs) without calling any AI.
Cover these cases: two working engines prove all 7 levels; a broken engine causes N3 and N5 to fail; an incorrect answer fails;
a reviewer that approves everything fails N6; resultado-final.json is only created if I say yes; the API key is removed from the environment.
```

Check that `python3 -m unittest discover -s testes -p 'teste_*.py'` reports `OK` (18 tests in the repository version).

## Step 5: The live mission (⚙️ program + 🤖 AIs)

```bash
python3 declaude.py missao
python3 declaude.py missao --derrubar codex
```

With two AIs, each mission uses 6 calls from your quota.

Check that the output ends with `Provado nesta missão: N de 7` (Proved in this mission: N of 7) and that the new folder contains `relatorio.json`. If the count is below 7, the line marked `[ ]` tells you what was missing.

## Repeat every month

The kit runs on demand. Run it once a month and whenever you change plans, models, or rules. Previous results stay in `minha-ia/`.

## Troubleshooting

| What you see | What to do |
|---|---|
| `programa não encontrado neste computador` (program not found on this computer) | Install the AI tool or disable it in `motores.json`. |
| `saiu com código 1` (exited with code 1) | Run the AI command on its own in the terminal. The usual cause is a sign-in issue or a plan limit. |
| `passou de 180 s` (exceeded 180 s) | Increase the timeout with `--limite 400`. |
| `errado` (incorrect) for an AI | Open `tarefa-<IA>.txt` in the mission folder and compare it with the answer key. |
| `não serviu de conferente` (failed as a reviewer) | Change the order in `motores.json` or clarify the rules in `pedido.md`. |

## Next steps

1. Create `tarefas/<name>/` with a task of your own that contains no customer data, then run it with `--tarefa <name>`.
2. Add a third AI to `motores.json`.
3. Run `python3 declaude.py nota` and follow the kit it recommends.