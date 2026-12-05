# 2. Crie um dicionário de um produto (nome, preço, estoque). Aumente o preço em 10% e adicione a chave "categoria".

produto = {
    "nome": "Teclado - Mecânico",
    "preco": 200.00,
    "estoque": 15
}

produto["preco"] = round(produto["preco"] * 1.10)
produto["categoria"] = "perifericos"

print(produto["preco"])