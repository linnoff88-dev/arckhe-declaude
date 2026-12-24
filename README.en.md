# Declaude

[![Declaude: switch AIs and keep working](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-declaude/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

AI pricing, rules, and account terms can change without your input. Declaude is a free kit for people who work with AI every day and currently depend on a single company. It shows you which of the 7 levels you’re stuck on and runs a small task with two AIs, simulating an outage to prove that the other can take over. This is not about dropping Claude. It is about getting the best from each AI without depending on any of them. You’ll need Python 3.9 or later. The live mission also requires you to be signed in to Claude Code and Codex.

## 📖 User guide

Full guide with the 7-question assessment at **https://linnoff88-dev.github.io/arckhe-declaude/guia/en/** · Build from scratch with **[PLAYBOOK.en.md](PLAYBOOK.en.md)** · Read the text that started it all in **[MANIFESTO.en.md](MANIFESTO.en.md)**

## Ask your AI to walk through it with you

```
Read the repository at https://github.com/linnoff88-dev/arckhe-declaude (README and declaude.py). Explain in plain language what it tests and what it doesn't prove. Don't change anything yet.
Once I say yes:
1. Download the kit into a folder of mine and run the tests.
2. Ask me the 7 assessment questions one at a time, then tell me where I'm stuck and what to do next.
3. Run the simulated mission and explain each level to me.
4. Check whether I'm signed in to Claude Code and Codex. If I am, tell me that the live mission uses 6 calls from my quota and run it only after I say yes.
5. Help me pick a small task of my own with no client data, then set it up in tarefas/ with a correct answer that I can verify.
Add --lang en to every declaude.py command. Don't apply any fixes without my approval, and never publish my files.
```

## What’s in the kit

This kit helps you keep working when you switch AIs, whether by choice or necessity. It includes the following.

**One program (`declaude.py`) that does three things**

| Feature | What it does | Command |
|---|---|---|
| Levels | Shows the 7 levels and the question for each | `niveis` |
| Assessment | Asks the 7 questions, tells you where you’re stuck, and suggests the next step | `nota` |
| Mission | Runs a task through all 7 levels using your AIs or in simulation mode, then saves a report | `missao` |

**Also included**

- **[Three ready-to-run tasks](tarefas/)** covering the cake shop in Portuguese, English, and Spanish, with the correct answer for each.
- **[AI list](motores.json)** where you can enable, disable, and reorder the AIs.
- **[Manifesto](MANIFESTO.en.md)** with the text that started the project.
- **[Playbook](PLAYBOOK.en.md)** showing how to build the program from scratch.
- **[Our mission reports](medicoes/)** with a call-by-call record of the five live runs.
- **[18 tests](testes/)** to check that the program works on your computer.

## The 7 levels and the kits that help

| Level | What the mission proves | Free ARCKHÉ AI kits |
|---|---|---|
| N1 Own data | The prompt, data, and answers are stored in files you own | [plano-b-da-ia](https://github.com/linnoff88-dev/plano-b-da-ia), [protegendo-seus-repos](https://github.com/linnoff88-dev/protegendo-seus-repos) |
| N2 Independent interfaces | The same command calls both AIs | [opencode-distri](https://github.com/linnoff88-dev/opencode-distri), [sala-multiplayer](https://github.com/linnoff88-dev/sala-multiplayer) |
| N3 Diversified inference | Both AIs get the same task right | [ia-com-rota-reserva](https://github.com/linnoff88-dev/ia-com-rota-reserva), [ia-privada-3-niveis](https://github.com/linnoff88-dev/ia-privada-3-niveis) |
| N4 Own agents | Both AIs follow the same instruction file | [agente-claude-codex](https://github.com/linnoff88-dev/agente-claude-codex), [ia-mesmo-padrao](https://github.com/linnoff88-dev/ia-mesmo-padrao) |
| N5 Independent orchestration | One AI goes down and the next in line delivers the result | [ia-com-rota-reserva](https://github.com/linnoff88-dev/ia-com-rota-reserva), [painel-agentes](https://github.com/linnoff88-dev/painel-agentes) |
| N6 Independent auditing | A second AI approves the correct answer and catches a deliberately planted error | [revisao-cruzada](https://github.com/linnoff88-dev/revisao-cruzada) |
| N7 Supervised self-correction | The fix is tested and awaits your approval | [agente-que-aprende](https://github.com/linnoff88-dev/agente-que-aprende), [loop-r](https://github.com/linnoff88-dev/loop-r) |

---

## Installation

Requires only the Python 3.9+ standard library. Tested on Linux with Python 3.12 (December 24, 2026). macOS and Windows were not tested.

```bash
git clone https://github.com/linnoff88-dev/arckhe-declaude
cd declaude
python3 -m unittest discover -s testes -p 'teste_*.py'
python3 declaude.py nota --lang en
python3 declaude.py missao --simulado --lang en
python3 declaude.py missao --lang en
```

| Command | What it does | Uses AI? |
|---|---|---|
| `python3 declaude.py niveis --lang en` | Shows the 7 levels | No |
| `python3 declaude.py nota --lang en` | Asks the 7 questions. Use `--respostas yynnnnn` to supply the answers directly | No |
| `python3 declaude.py missao --simulado --lang en` | Runs through the mission with preset answers | No |
| `python3 declaude.py missao --lang en` | Runs a live mission with the enabled engines | 6 calls with two engines |
| `python3 declaude.py missao --derrubar codex --lang en` | Selects which AI to simulate an outage for | 6 calls with two engines |

All commands accept `--lang en` and `--lang es`. The mission saves the answers, `registro.jsonl`, `proposta.json`, and `relatorio.json` in `minha-ia/<date>/` or in the folder specified by `--saida <new-folder>`. The program exits with code 0 when all 7 levels are proven and code 1 when any level falls short.

**Switching AIs**  
Edit `motores.json`. Each engine is a command that reads the text from standard input and returns its answer on standard output. The order in the file determines the order in which the engines are tried. The example `modelo-local` engine is disabled by default and was not benchmarked.

**Running your own task**  
Create `tarefas/<name>/` with `pedido.md` for the instructions, `entrada.txt` for the data, and `gabarito.json` for the correct answer, which must contain at least one number. Run `python3 declaude.py missao --tarefa <name> --lang en`. The AI’s answer must match the answer key exactly, so choose a task with a precise result.

**Security**  
Each AI runs in an empty temporary folder. Claude runs with tools disabled, and Codex runs in read-only mode, which restricts writes while still allowing disk reads. The program removes the API keys listed in `motores.json` from the environment so the engines use your subscription sign-in. The task prompt, data, and answers are sent to the AI providers. Check your contract before using client data.

## What we measured

On December 24, 2026, we ran 5 live missions (4 in Portuguese and 1 in English) with Claude Code 2.1.358 and Codex CLI 0.179.0 using subscription sign-ins. All 5 proved all 7 levels. The 30 calls took between 3.3 and 9.0 seconds each. Codex served as the auditor in all 5 runs. Claude was not tested in that role. All five reports are in [`medicoes/`](medicoes/). The task was simple and the sample was small. The runs demonstrate that failover works and leave open which AI performs better.

## The process from start to finish

| Step | What to do | Command | Who |
|---|---|---|---|
| 1 | Find out where you’re stuck | `python3 declaude.py nota --lang en` | 🧠 You |
| 2 | See how it works without using your quota | `python3 declaude.py missao --simulado --lang en` | ⚙️ Program |
| 3 | Run it with two AIs | `python3 declaude.py missao --lang en` | ⚙️ Program + 🤖 AIs |
| 4 | Decide whether to apply the fix | Enter `y` or `n` at the prompt | 🧠 You |
| 5 | Reach the next level | Use the kit recommended by the assessment | 🧠 You + 🤖 AI |
| 6 | Create your own task and repeat monthly | `python3 declaude.py missao --tarefa <name> --lang en` | 🧠 You |

## About the name

Other projects go by the name Declaude, including some designed to help people move away from Claude. ARCKHÉ AI’s Declaude keeps Claude as one of the options and is unaffiliated with those projects, Anthropic, and OpenAI. It respects account blocks, limits, and rules.

MIT license.