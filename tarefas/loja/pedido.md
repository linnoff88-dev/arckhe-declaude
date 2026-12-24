Leia as mensagens de uma loja de bolos e monte a lista final de pedidos.
Regras:
- Cada cliente aparece uma vez só, com o pedido final dele, na ordem em que apareceu.
- Se a pessoa mudou o pedido, vale a última versão. Se cancelou, ela sai da lista.
- Use os preços da tabela que está nas mensagens.
Responda só com um JSON, sem texto antes nem depois, neste formato:
{"pedidos": [{"cliente": "Nome", "itens": {"produto": 1}, "total": 0}], "total_geral": 0}
Escreva o nome dos produtos igual ao da tabela, em minúsculas.
