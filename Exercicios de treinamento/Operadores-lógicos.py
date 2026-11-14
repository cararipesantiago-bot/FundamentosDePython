# Operadores lógicos
# and - ambas as expressões tem que ser verdadeira
# or - Basta uma das expressões ser verdadeiras
# not - Inverter o resultado lógico

idade = int(input("Qual é sua idade? "))
ingreso = input("Você tem ingresso? s/n ")

# conjugar com o operador and
if not(idade >= 18 or ingreso == 's') :
    print("Seja bem-vindo a festa")
else :
    print("você não pode entrar na festa")