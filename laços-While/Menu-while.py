opcao = "-1"

while opcao != 0 :
    # colocar o menu aqui, com 4 opções onde a op'ão
    # 1) Opção 1
    # 2) Opção 2
    # 3) Opção 3
    # 4) Opção 4
    # 0) Sair
    print("Menu")
    print("Escolha uma opcão: ")
    print("1) carro")
    print("2) moto")
    print("3) bicicleta")
    print("4) andando")
    print("0) sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1 :
        print("Você decidiu ir de carro.")
    elif opcao == 2 :
        print("Você decidiu ir de moto.")
    elif opcao == 3 :
        print("Você decidiu ir de bicicleta.")
    elif opcao == 4 :
        print("Você decidiu ir andando.")
    elif opcao == 0 :
        print("Saindo do programa.")
    else :
        print("opção inválida.")