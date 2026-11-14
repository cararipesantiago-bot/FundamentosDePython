# Elabore um programa para cálculo de preços de produtos, que solicite o preço de compra do produto e o percentual a ser aplicado em cima desse valor para a venda. Calcule e exiba o preço de venda do produto. Se o percentual a ser aplicado for inferior a 50%, exiba uma mensagem informando ao usuário que o produto será vendido com uma margem muito pequena de lucro.

# Entrada
preço = float(input("Qual o valor do produto? "))
percentual = float(input("Qual o percentual a ser aplicado em cima do valor? "))

# Processamento
if percentual < 50 :
    print("O produto terá uma margem muito pequena de lucro possuindo um valor")
else :
    soma1 = preço * (percentual / 100)
    soma2 = soma1 + preço
    print(f"O valor do produto com um percentual de {percentual} será {soma2} R$")