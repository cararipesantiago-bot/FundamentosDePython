# 2. Peça ao usuário 4 números, guarde numa lista e mostre a soma.
soma = 0

numeros = []

for i in range(1, 5) :
    num = int(input("Digite um número: "))
    soma = soma + num
    numeros.append(num)

print(numeros)
print(f"A soma dos 4 numero é: {soma}")