recibo_pedido = "1042"
cliente = "Ana"
produto = "Pastel de queijo"
quantidade_pedido = 3
valor_produto = 8.5
Taxa_de_entrega = 6.0
subtotal = quantidade_pedido * valor_produto

def calcular_total(subtotal, taxa_entrega):
    return subtotal + taxa_entrega

print(f"Recibo do pedido {recibo_pedido}")
print(f"Cliente: {cliente}")
print(f"{quantidade_pedido} x {produto}: {subtotal}")
print(f"Taxa de entrega: {Taxa_de_entrega}")
return_total = calcular_total(subtotal, Taxa_de_entrega)
print(f"Total: {return_total}")