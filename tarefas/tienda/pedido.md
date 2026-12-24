Lee los mensajes de una tienda de pasteles y arma la lista final de pedidos.
Reglas:
- Cada cliente aparece una sola vez, con su pedido final, en el orden en que apareció.
- Si la persona cambió el pedido, vale la última versión. Si lo canceló, sale de la lista.
- Usa los precios de la lista que está en los mensajes.
Responde solo con un JSON, sin texto antes ni después, en este formato:
{"pedidos": [{"cliente": "Nombre", "productos": {"producto": 1}, "total": 0}], "total_general": 0}
Escribe el nombre de los productos igual que en la lista, en minúsculas.
