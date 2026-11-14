# Solicite a temperatura para o usuário. Se estiver abaixo de 16 graus, informe ao usuário para uma blusa. ao final escreva fim do programa

# entrada
temperatura = float(input("Qual a temperatura: "))

# processamento
if temperatura <= 16 :
    print("Pegue uma blusa porque está frio")
else :
    print("Pegue um óculos de sol")

print("")
print("fim do programa.")