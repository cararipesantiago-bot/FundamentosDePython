# Faça um programa que receba um número do usuário e informe se este número é par ou ímpar.


# Entrada

num = int(input("Digite o seu número: "))


# Processamento
if num % 2 == 0 :
    print(f"{num} é número é par")
if num % 2 == 1 :
    print(f"{num} é impar")