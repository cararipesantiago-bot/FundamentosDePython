# Com base na estrutura de repetição while e seleção apresentada no código modelo, desenvolva um programa em Python que funcione como uma calculadora com menu, permitindo realizar as 4 operações matemáticas básicas (soma, subtração, multiplicação e divisão).

def saudacao() :
    print("Olá, boa tarde :)")

def somar(n1, n2):
    return n1 + n2

def subtração(n1, n2):
    return n1 - n2

def multiplicacao(n1, n2):
    return n1 * n2

def divisao(n1, n2):
    return n1 / n2
# calculadora

print("")
print("")
print("|************************************|")
print("|            Calculadora             |")
print("|************************************|")
print("")
print("")

saudacao()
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
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        soma = somar(n1, n2) # retorno da função
        print(f"O resultado da soma é {soma}")
    
    elif opcao == 2:
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        soma1 = subtração(n1, n2)
        print(f"O resultado da subtração é {soma1}")
    
    elif opcao == 3 :
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        soma2 = multiplicacao(n1, n2)
        print(f"O resultado da multiplicação é {soma2}")
    
    elif opcao == 4 :
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        soma3 = divisao(n1, n2)        
        if soma3 == 0 :
            print("Valor indefinido - divisão por zero")
        else:
            print(f"O resultado da divisão é {soma3}")
    
    elif opcao == 0 :
        print("Sair do programa")
    
    else :
        print("Opção inválida, por favor verificar")