# Definições das funções
def saudacao() :
    print("Olá")


# Código do programa
saudacao()

# crie uma função com nome que você quiser e que printe qualquer coisa.
# logo em seguida você deverá chamar esta função

def naruto() :
    print("Saaaaaasuuuuukeeeeee")

def impprimiNome(nome) :
    print(f"nome informado: {nome}")

def nomeCompleto(nome, sobrenome):
    print(f"Nome: {nome}")
    print(f"Sobrenome: {sobrenome}")
    print(f"Nome Completo: {nome} {sobrenome}")

print("")
naruto()

print("")
impprimiNome("cauã")

print("")
nomeCompleto("Cauã", "Araripe Santiago")

# crie uma função chamada dobro que recebe um número e imprimao seu dobro

def dobro(n):
    print(f"Dobro de {n} é {n * 2}")

print("")
dobro(2)

# função com retorno
def devolveLivro(livro) :
    return f"Devolução: {livro}"

print("")
devolucao = devolveLivro("Ação sob Fogo")
print(devolucao)

def dobro2(n):
    return f"Devolução do número com o dobro: {n * 2}"

print("")
devolucao2 = dobro2(5)
print(devolucao2)