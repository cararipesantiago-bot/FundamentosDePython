# Faça um programa que receba 15 números inteiros e imprima na tela a somatória dos 15 números.

soma = 0

for x in range(1, 16):
    numero = int(input(f"Digite o {x}º número inteiro: "))
    soma = soma + numero

print(f"\nA somatória dos 15 números é: {soma}")