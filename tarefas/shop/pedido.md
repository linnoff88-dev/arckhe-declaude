Read the messages sent to a cake shop and build the final list of orders.
Rules:
- Each customer appears only once, with their final order, in the order they first appeared.
- If someone changed the order, the last version counts. If they cancelled, leave them out.
- Use the prices from the price list in the messages.
Reply with JSON only, no text before or after, in this format:
{"orders": [{"customer": "Name", "items": {"product": 1}, "total": 0}], "grand_total": 0}
Write product names exactly as in the price list, in lowercase.
