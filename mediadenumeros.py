num = float(input("Digite um número: "))
soma = 0
contador = 0
while num != 0:
    soma = soma + num
    contador = contador + 1
    num = float(input("Digite outro número: "))
if contador > 0:
    print(f"A média é {soma / contador}")
else:
    print("Nenhum número foi digitado.")
