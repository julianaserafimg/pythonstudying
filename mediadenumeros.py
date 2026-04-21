num = float(input("Digite um número: "))
soma = 0
contador = 1
while num != 0:
    soma = soma + num
    contador = contador + 1
    num = float(input("Digite outro número: "))
print(f"A média é {soma/contador}")