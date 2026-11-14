# 8) Faça um programa que receba o nome, cargo e salário de um funcionário. Se o funcionário ganhar abaixo de 1000 reais, calcule o salário acrescido de 10%. Ao final exiba o nome, o cargo e o salário desse funcionário.

# Entrada
nome = input("Qual o seu nome? ")
cargo = input("Qual o seu cargo? ")
salario = float(input("Quanto você ganha? "))
acrescimo = 0.1

# Processamento
if salario < 1000.00 :
    print("terá um aumento de 10%")
    soma1 = salario * acrescimo
    soma2 = salario + soma1
    print(f"{nome} você esta no cargo {cargo}, o seu salario atual é {soma2}")
else :
    print(f"{nome} você esta no cargo {cargo}, o seu salario já é alto demais não terá acrescimo.")