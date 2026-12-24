# Playbook: construa o Declaude da pasta vazia

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)** · [README](README.md) · [Guia](https://linnoff88-dev.github.io/arckhe-declaude/guia/)

## O que você vai construir

Um programa que entrega a mesma tarefa a duas IAs, derruba uma no meio, põe a outra para conferir e só aplica um conserto com o seu sim. No fim, ele diz quais dos 7 níveis de independência foram provados.

```mermaid
flowchart TD
    A[Tarefa em arquivos seus] --> B[Uma função chama qualquer IA]
    B --> C[IA 1]
    B --> D[IA 2]
    C --> E{Igual à resposta certa?}
    D --> E
    E --> F[IA 1 cai: a fila passa para a IA 2]
    F --> G[Erro plantado: a outra IA precisa pegar]
    G --> H[Conserto proposto e testado]
    H --> I{Seu sim}
    I --> J[Aplicado]
```

## Antes de começar

- Python 3.9 ou mais novo. Testado em Linux com Python 3.12, em 24/12/2026.
- Claude Code e Codex instalados e com login. Cada um pede o plano da própria empresa: confira o preço no site dela.
- Sem as duas IAs, dá para ir até o passo 4: no passo 3, copie o `declaude.py` do repositório em vez de pedir para a IA; no passo 4, copie o arquivo de testes. Os testes usam motores de mentira e não chamam IA. Só o passo 5 fica de fora.

## A árvore final

```
declaude/
├── declaude.py        o programa: niveis, nota e missao
├── motores.json       a lista de IAs, na ordem da fila
├── niveis.json        os 7 níveis: nome, pergunta, próximo passo e kits
├── tarefas/loja/      pedido.md, entrada.txt e gabarito.json (shop em inglês, tienda em espanhol)
└── testes/teste_declaude.py
```

## Passo 1: a tarefa com resposta certa (🧠 você)

Sem resposta certa guardada, não dá para saber se a segunda IA serve. Crie a pasta e escreva os três arquivos: as instruções, os dados e o gabarito.

```bash
mkdir -p declaude/tarefas declaude/testes && cd declaude
```

Copie a pasta [`tarefas/`](tarefas/) inteira: a loja é a tarefa em português, e os testes também usam a shop (inglês) e a tienda (espanhol). Na sua tarefa, ponha armadilhas de verdade: na loja, uma cliente troca o pedido e outra cancela.

Conferência: `python3 -c "import json;print(json.load(open('tarefas/loja/gabarito.json'))['total_geral'])"` → `350`

## Passo 2: a lista de IAs (🧠 você)

Crie `motores.json`. Cada IA é um comando que lê o pedido da entrada padrão e escreve a resposta na saída.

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

`remover_env` tira as chaves de API do ambiente, para o teste usar a assinatura. A versão do repositório tira mais algumas.

Conferência: `python3 -m json.tool motores.json` mostra o arquivo sem erro. Se você tem o Claude Code: `echo "Responda só: ok" | claude -p --safe-mode --tools ""` → `ok`

## Passo 3: o programa (🤖 Claude Code ou Codex)

Copie também [`niveis.json`](niveis.json). Depois, cole este pedido:

```
Crie declaude.py só com a biblioteca padrão do Python 3.9, com os comandos niveis, nota e missao.
- nota: 7 perguntas de sim ou não, lidas de niveis.json. O nível é o número de respostas sim em sequência, a partir da primeira.
- missao: copia a tarefa para uma pasta nova e grava ali cada resposta e um registro.jsonl.
- Uma função só chama qualquer IA de motores.json: pedido pela entrada padrão, limite de tempo, pasta temporária vazia, sem as variáveis de remover_env.
- N3: todas as IAs fazem a tarefa; compare o JSON com o gabarito, sem perguntar a uma IA se está certo.
- N5: pule a primeira IA da fila (ou a de --derrubar) e passe o pedido à próxima.
- N6: uma IA diferente do autor confere duas listas, a certa e uma com erro plantado. Só vale se aprovar a certa e reprovar a errada.
- N7: a IA propõe o conserto, o programa compara com o gabarito e grava proposta.json. Só grava resultado-final.json depois do meu sim.
- --simulado usa respostas prontas, avisa isso na tela e grava provado = false no relatório.
- No fim, grave relatorio.json com os 7 níveis e as chamadas. Aceite também --tarefa, --saida, --motores, --limite (segundos por chamada) e --lang pt, en ou es.
Nunca escreva por cima de uma pasta que já existe.
```

Compare com o [`declaude.py`](declaude.py) do repositório. Sem IA para construir, copie esse arquivo.

Conferência: `python3 declaude.py missao --simulado` → `Caminho simulado: 7 de 7 níveis percorridos, nenhum provado`

## Passo 4: os testes (🤖 Claude Code ou Codex)

```
Crie testes/teste_declaude.py com unittest. Use motores de mentira (pequenos programas Python), sem chamar IA.
Cubra: dois motores bons provam os 7 níveis; motor quebrado derruba N3 e N5; resposta errada não passa;
conferente que aprova tudo reprova no N6; sem o meu sim não existe resultado-final.json; chave de API sai do ambiente.
```

Conferência: `python3 -m unittest discover -s testes -p 'teste_*.py'` → `OK` (18 testes na versão do repositório)

## Passo 5: a missão de verdade (⚙️ programa + 🤖 IAs)

```bash
python3 declaude.py missao
python3 declaude.py missao --derrubar codex
```

São 6 chamadas da sua cota em cada missão, com duas IAs.

Conferência: a tela termina com `Provado nesta missão: N de 7`, e a pasta nova tem `relatorio.json`. Se der menos de 7, a linha com `[ ]` diz o que faltou.

## Repetir todo mês

Não há serviço ligado: o kit só roda quando você chama. Repita uma vez por mês e sempre que mudar de plano, de modelo ou de regra. Os resultados antigos ficam em `minha-ia/`.

## Quando der errado

| O que aparece | O que fazer |
|---|---|
| `programa não encontrado neste computador` | instale a IA ou desligue-a em `motores.json` |
| `saiu com código 1` | rode o comando da IA sozinho no terminal; costuma ser login ou limite do plano |
| `passou de 180 s` | aumente com `--limite 400` |
| `errado` numa IA | abra `tarefa-<IA>.txt` na pasta da missão e compare com o gabarito |
| `não serviu de conferente` | troque a ordem em `motores.json` ou deixe as regras mais claras em `pedido.md` |

## Próximos passos

1. Crie `tarefas/<nome>/` com uma tarefa sua, sem dado de cliente, e rode com `--tarefa <nome>`.
2. Acrescente uma terceira IA em `motores.json`.
3. Rode `python3 declaude.py nota` e siga o kit que ele indicar.
