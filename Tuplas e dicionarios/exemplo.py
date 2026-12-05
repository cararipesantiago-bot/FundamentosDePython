# -------------- tuplas ----------------
tuplas = ()
data_nascimento = (5, 5, 2010)
print(data_nascimento)

# desempacotar a tupla
dia, mes, ano = data_nascimento

print(f"O pietro nasceu em: {dia}/{mes}/{ano}")

# ---------------- dicionario ------------------

nomes = ["brenda", "thiago", "kelvyn"]

aluna = {"nome": "brenda", "idade": 25, "nota": 10} #chave: valor
aluno = {"nome": "thiago", "idade": 20, "nota": 9.9} #chave: valor

print(aluno.get("idade"))
print(aluno.items())

for chave, valor in aluno.items():
    print(chave, "->" , valor)

alunos = [
    {"nome": "brenda", "idade": 25, "nota": 10},
    {"nome": "kelvyn", "idade": 18, "nota": 9.9},
    {"nome": "thiago", "idade": 50, "nota": 11},
    {"nome": "julia", "idade": 25, "nota": 10} 
] # lista de dicionario!!!!

for i in alunos:
    print(i["nome"], "tirou a nota: ", i["nota"])