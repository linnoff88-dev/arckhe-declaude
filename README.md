# Declaude

[![Declaude: troque de IA, o trabalho continua](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-declaude/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Preço, regra e conta de IA mudam sem pedir a sua opinião. O Declaude é um kit gratuito para quem trabalha com IA todo dia e hoje depende de uma empresa só. Ele mostra em qual dos 7 níveis você está preso e roda uma tarefa pequena com duas IAs, simulando a queda de uma, para provar que a outra assume. Não é para largar o Claude: é para usar o melhor de cada IA sem depender de nenhuma. Precisa de Python 3.9 ou mais novo; a missão real precisa do Claude Code e do Codex com login.

## 📖 Guia de uso

Guia completo, com o teste de 7 perguntas: **https://linnoff88-dev.github.io/arckhe-declaude/guia/** · Construir do zero: **[PLAYBOOK.md](PLAYBOOK.md)** · O texto que deu origem: **[MANIFESTO.md](MANIFESTO.md)**

## Peça para a sua IA fazer com você

```
Leia o repositório https://github.com/linnoff88-dev/arckhe-declaude (README e declaude.py). Me explique em linguagem simples o que ele testa e o que ele não prova. Não mude nada ainda.
Depois do meu sim:
1. Baixe o kit numa pasta minha e rode os testes.
2. Me faça as 7 perguntas da nota, uma por vez, e diga onde estou preso e qual é o próximo passo.
3. Rode a missão simulada e me explique cada nível.
4. Veja se tenho o Claude Code e o Codex com login. Se tiver, me diga que a missão real gasta 6 chamadas da minha cota e só rode com o meu sim.
5. Me ajude a escolher uma tarefa minha, pequena e sem dado de cliente, para criar em tarefas/ com a resposta certa que eu conferir.
Não aplique nenhum conserto sem a minha aprovação e nunca publique os meus arquivos.
```

## O que vem no kit

Este kit serve para o seu trabalho continuar quando você trocar de IA, por escolha ou por necessidade. Para isso, você recebe:

**Um programa (`declaude.py`) que faz 3 coisas:**

| Peça | Para que serve | Comando |
|---|---|---|
| Níveis | Mostra os 7 níveis e a pergunta de cada um | `niveis` |
| Nota | Faz as 7 perguntas, diz onde você está preso e indica o próximo passo | `nota` |
| Missão | Roda uma tarefa pelos 7 níveis, com as suas IAs ou no modo simulado, e grava um relatório | `missao` |

**E o que vem junto:**

- **[Três tarefas prontas](tarefas/)**: a loja de bolos em português, inglês e espanhol, com a resposta certa.
- **[Lista de IAs](motores.json)**: onde você liga, desliga e muda a ordem.
- **[Manifesto](MANIFESTO.md)**: o texto que deu origem ao projeto.
- **[Playbook](PLAYBOOK.md)**: como construir o programa do zero.
- **[Relatórios das nossas missões](medicoes/)**: as cinco rodadas reais, chamada por chamada.
- **[18 testes](testes/)**: conferem se o programa funciona no seu computador.

## Os 7 níveis e os kits que ajudam

| Nível | O que a missão prova | Kits grátis do ARCKHÉ AI |
|---|---|---|
| N1 Dados próprios | pedido, dados e respostas ficam em arquivos seus | [plano-b-da-ia](https://github.com/linnoff88-dev/arckhe-plano-b-da-ia), [protegendo-seus-repos](https://github.com/linnoff88-dev/arckhe-protegendo-seus-repos) |
| N2 Interfaces independentes | o mesmo comando chama as duas IAs | [opencode-distri](https://github.com/linnoff88-dev/arckhe-opencode-distri), [sala-multiplayer](https://github.com/linnoff88-dev/arckhe-sala-multiplayer) |
| N3 Inferência diversificada | as duas acertam a mesma tarefa | [ia-com-rota-reserva](https://github.com/linnoff88-dev/arckhe-ia-com-rota-reserva), [ia-privada-3-niveis](https://github.com/linnoff88-dev/arckhe-ia-privada-3-niveis) |
| N4 Agentes próprios | as duas seguem o mesmo arquivo de instruções | [agente-claude-codex](https://github.com/linnoff88-dev/arckhe-agente-claude-codex), [ia-mesmo-padrao](https://github.com/linnoff88-dev/arckhe-ia-mesmo-padrao) |
| N5 Orquestração independente | uma cai e a próxima da fila entrega | [ia-com-rota-reserva](https://github.com/linnoff88-dev/arckhe-ia-com-rota-reserva), [painel-agentes](https://github.com/linnoff88-dev/arckhe-painel-agentes) |
| N6 Auditoria independente | outra IA aprova o certo e pega o erro plantado | [revisao-cruzada](https://github.com/linnoff88-dev/arckhe-revisao-cruzada) |
| N7 Autocorreção supervisionada | o conserto é testado e espera o seu sim | [agente-que-aprende](https://github.com/linnoff88-dev/arckhe-agente-que-aprende), [loop-r](https://github.com/linnoff88-dev/arckhe-loop-r) |

---

## Instalação técnica

Só biblioteca padrão do Python 3.9+. Testado em Linux com Python 3.12 (24/12/2026); macOS e Windows não foram testados.

```bash
git clone https://github.com/linnoff88-dev/arckhe-declaude
cd declaude
python3 -m unittest discover -s testes -p 'teste_*.py'
python3 declaude.py nota
python3 declaude.py missao --simulado
python3 declaude.py missao
```

| Comando | O que faz | Usa IA? |
|---|---|---|
| `python3 declaude.py niveis` | mostra os 7 níveis | não |
| `python3 declaude.py nota` | faz as 7 perguntas; `--respostas ssnnnnn` responde direto | não |
| `python3 declaude.py missao --simulado` | percorre o caminho com respostas prontas | não |
| `python3 declaude.py missao` | roda de verdade com os motores ligados | 6 chamadas com dois motores |
| `python3 declaude.py missao --derrubar codex` | escolhe qual IA finge que caiu | 6 chamadas com dois motores |

Todos aceitam `--lang en` e `--lang es`. A missão grava tudo em `minha-ia/<data>/` (ou em `--saida <pasta nova>`): as respostas, `registro.jsonl`, `proposta.json` e `relatorio.json`. O programa sai com 0 quando os 7 níveis foram provados e com 1 quando faltou algum.

**Trocar de IA:** edite `motores.json`. Cada motor é um comando que recebe o texto pela entrada padrão e responde pela saída. A ordem do arquivo é a ordem da fila. O exemplo `modelo-local` vem desligado e não foi medido.

**A sua tarefa:** crie `tarefas/<nome>/` com `pedido.md` (as instruções), `entrada.txt` (os dados) e `gabarito.json` (a resposta certa, com pelo menos um número). Rode `python3 declaude.py missao --tarefa <nome>`. A resposta da IA precisa ser igual ao gabarito, então sirva-se de tarefas com resultado exato.

**Segurança:** cada IA roda numa pasta temporária vazia. O Claude é chamado sem ferramentas; o Codex, em modo só leitura (que limita a escrita, não a leitura do disco). O programa tira do ambiente as chaves de API listadas em `motores.json`, para usar o login da assinatura. O pedido, os dados e as respostas da tarefa vão para as empresas dessas IAs: não use dado de cliente sem conferir o contrato.

## O que foi medido

Em 24/12/2026, 5 missões reais (4 em português, 1 em inglês) com Claude Code 2.1.358 e Codex CLI 0.179.0, pela assinatura: as 5 provaram os 7 níveis. Foram 30 chamadas, de 3,3 a 9,0 segundos cada. O Codex foi o conferente nas 5; o Claude nesse papel não foi medido. Os cinco relatórios estão em [`medicoes/`](medicoes/). É uma tarefa fácil e a amostra é pequena: mostra que a troca funciona, não qual IA é melhor.

## O processo, do início ao fim

| passo | o quê | comando | quem |
|---|---|---|---|
| 1 | Ver onde você está preso | `python3 declaude.py nota` | 🧠 você |
| 2 | Ver o caminho sem gastar nada | `python3 declaude.py missao --simulado` | ⚙️ programa |
| 3 | Rodar com duas IAs | `python3 declaude.py missao` | ⚙️ programa + 🤖 IAs |
| 4 | Decidir sobre o conserto | responder s ou n na tela | 🧠 você |
| 5 | Subir o nível que falta | o kit que a nota indicou | 🧠 você + 🤖 IA |
| 6 | Criar a sua tarefa e repetir todo mês | `python3 declaude.py missao --tarefa <nome>` | 🧠 você |

## Sobre o nome

Há outros projetos chamados Declaude, alguns feitos para sair do Claude. Este é do ARCKHÉ AI, mantém o Claude como uma das opções e não tem ligação com eles, com a Anthropic nem com a OpenAI. Nada aqui contorna bloqueio, limite ou regra de conta.

Licença MIT.
