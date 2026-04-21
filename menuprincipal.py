while True:
    print("1-Olá!\n2-Soma\n3-Sair")

    opcao = int(input("Escolha uma opção "))
    if opcao == 1:
        print("Olá")
    elif opcao == 2:
        a = int(input("Digite um numero: "))
        b = int(input("Digite outro número: "))
        soma = a + b
        print(soma)
    elif opcao == 3:
        break
   