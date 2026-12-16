while True:
    print("1-Olá!\n2-Soma\n3-Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("Olá!")

    elif opcao == "2":
        a = int(input("Digite um número: "))
        b = int(input("Digite outro número: "))
        soma = a + b
        print(f"A soma é {soma}")

    elif opcao == "3":
        break

    else:
        print("Opção inválida!")
   
