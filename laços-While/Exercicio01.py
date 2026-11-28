# Com base na estrutura de repetição while e seleção apresentada no código modelo, desenvolva um programa em Python que funcione como uma calculadora com menu, permitindo realizar as 4 operações matemáticas básicas (soma, subtração, multiplicação e divisão).

print("")
print("")
print("|************************************|")
print("|            Calculadora             |")
print("|************************************|")
print("")
print("")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
opcao = -1

while opcao != 0 :
    print("Menu")
    print("\t 1) Soma")
    print("\t 2) Subtração")
    print("\t 3) Multiplicação")
    print("\t 4) Divisão")
    print("\t 0) Sair do programa")

    opcao = float(input("Escolha a opção desejada: "))

    if opcao == 1 :
        soma = num1 + num2
        print(f"O resultado da soma é {soma}")
    elif opcao == 2:
        soma1 = num1 - num2
        print(f"O resultado da subtração é {soma1}")
    elif opcao == 3 :
        soma2 = num1 * num2
        print(f"O resultado da multiplicação é {soma2}")
    elif opcao == 4 :
        soma3 = num1 / num2
        if soma3 == 0 :
            print("Valor indefinido - divisão por zero")
        else:
            print(f"O resultado da divisão é {soma3}")
    elif opcao == 0 :
        print("Sair do programa")
    else :
        print("Opção inválida, por favor verificar")