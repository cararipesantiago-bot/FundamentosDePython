# Uma empresa decide dar aumento de 30% aos funcionários cujo salário é inferior a 500 reais. Escreva um programa que receba o salário de um funcionário e imprima o valor do salário reajustado ou uma mensagem caso o funcionário não tenha direito a aumento.

# Entrada
salario = float(input('Quanto você recebe? '))
acrescimo = 0.3

# processamento
print("")
print("")

print("|*****************************|")
print("|     Programa Reajuste       |")
print("|        Versão 1.0           |")
print("|*****************************|")

print("")
print("")

if salario < 500.00 :
    print("O funcionário tem direito a 30% de aumento")
    soma1 = salario * acrescimo
    soma2 = salario + soma1
    print(f"O salario atual do funcionário é de {soma2}R$")
    print("")
else :
    print("Você não tem direito há um almento")
    print("")