# Programa viagem ao parque

print("")
print("")
print("|************************************|")
print("|         Progrma Viagem             |")
print("|          ao Parque                 |")
print("|         Versão 1.0                 |")
print("|************************************|")
print("")
print("")
# Dirigir o próprio veículo
# Ir de uber
# Carona
# Ir a pé
# Não ir
# Opção invalida

print("Escolha uma opção")
print("\t 1) Carro próprio")
print("\t 2) Uber")
print("\t 3) Carona")
print("\t 4) Caminhando")
print("\t 5) Moto")
opcao = int(input("Opção: "))

if opcao == 1 :
    print("Você decidiu ir de carro próprio")
elif opcao == 2 :
    print("Você escolheu ir de uber")
elif opcao == 3 :
    print("Você decidiu ir de carona")
elif opcao == 4 :
    print("Você decidiu ir caminhando")
elif opcao == 5 :
    print("Você decidiu ir de moto")
else :
    print("Opção inválida")