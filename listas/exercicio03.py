# 3. Dada a lista [3, 8, 1, 9, 4, 7], crie uma nova lista só com os números maiores que 5 (dica: use for e if).

numeros = [3, 8, 1, 9, 4, 7]
numeros_maiores = []

for num in numeros :
    if num > 5:
        numeros_maiores.append(num)
        print(numeros_maiores)