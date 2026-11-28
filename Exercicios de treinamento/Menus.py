import os
os.system("cls" if os.name == "nt" else "clear")

# criar um menu de opção
    # Escolha uma opção:
    # 1-) soma total:
    # 2-) tabuada:

print("")
print("")
print("|************************************|")
print("|          Progrma menus             |")
print("|             Python                 |")
print("|           Versão 1.0               |")
print("|************************************|")
print("")
print("")

# criar um menu de opções:
    # Escolha uma opção
    #   1-) soma total:
    #   2-) tabuada:

# Desenha o menu
print("Escolha uma opção")
print("\t 1) Soma Total")
print("\t 2) Tabuada")
opcao = int(input("Opção: "))# captura a opção que o usuário digitar

if opcao == 1 :
    soma = 0

    for x in range(1, 3):
        numero = int(input(f"Digite o {x}º número inteiro: "))
        soma = soma + numero
        print(f"\nA somatória dos números é: {soma}")
        print("")
else :
    numero = int(input("Digite um número: "))
    print("")

    print(f"A tabuada do {numero}: ")
    print("")

    for x in range(1, 11) :
        print(f"{numero} x {x} = {numero * x}")