# Faça um programa que imprima na tela a tabuada de um número qualquer escolhido pelo usuário.

print("")
print("")
print("|************************************|")
print("|     Tabuada do número escolhido    |")
print("|************************************|")
print("")
print("")

numero = int(input("Digite um número"))
print("")

print(f"A tabuada do {numero}: ")
print("")

for x in range(1, 11) :
    print(f"{numero} x {x} = {numero * x}")