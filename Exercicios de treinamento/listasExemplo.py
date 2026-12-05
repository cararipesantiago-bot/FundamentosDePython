# cada da lista represenata um indice;

bancos = ["Caixa", "Bradesco"] # Cria uma lista
print(bancos)
print(f"Banco do indice 1 {bancos[1]}") # Para visualizar apenas um item;
print("")

# Para substituir um item;
bancos[1] = "Sando ander"
print(*bancos, sep= ", ") # Serve para  separar os itens da lista de um jeito específico
print("")

# Para adicionar um item no fim da lista;
bancos = bancos + ["Nubank"]
print(*bancos) # Imprimi sem conjetes e aspas;
bancos.append("Itaú") # Outro jeito de realizar um comando
print("")

# Para incluir um item em qualquer indice;
bancos.insert(0, "Banco do Brasil")
print(bancos)
print("")

# Para remove um item da lista;
bancos.remove("Caixa")
bancos.pop(0) # remoção pelo índice;
print(bancos)
print("")

# Organizar em ordem alfabetica priorizando as letras maiusculas;
bancos.sort()
print(bancos)
print("")

# Organiza em ordem alfabetica ignorando as letras maiusculas
bancos.sort(key=str.lower)
print(bancos)
print("")

# Serve para imprimir a quantidade de itens da minha lista;
print(len(bancos))
print("")

# Trabalhando com lista e laço;
itens_compra = [ # Criação da lista;
    "Arvore de natal",
    "Bolinhas",
    "Pisca pisca"
] # Criação da lista;

for item in itens_compra : # Introduzindo o for detro da lista;
    print("Rodou")
# item = armazena valores da lista, mas um por vez. Roda três vezes por conta da quantidade de itens da lista;
# Introduzindo o for dentro da lista;