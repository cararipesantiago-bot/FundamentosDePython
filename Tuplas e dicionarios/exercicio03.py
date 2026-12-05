# 3. Crie uma agenda (dicionário) com 3 contatos (nome → telefone). Peça um nome ao usuário e mostre o telefone; se não existir, mostre "Contato não encontrado" (dica: use .get()).
agenda = {
    "caua": "11 99999-1111",
    "joao": "11 85667-1324",
    "pedro": "11 59783-7984"
}

nome = input("Digite o nome do contato: ")
telefone = agenda.get(nome, "contato não encontrado.") # o get procura a informação no dicionário

print(telefone)