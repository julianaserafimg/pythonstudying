import random
import time

nome = input("Qual é o seu nome? ")

print(f"Adivinhe o número secreto, {nome}!")
print("Nível 1 - Fácil (10 tentativas)")
print("Nível 2 - Médio (7 tentativas)")
print("Nível 3 - Difícil (5 tentativas)")

nivel = input("Escolha a dificuldade: ").strip()

while nivel not in ["1", "2", "3"]:
    print("Escolha uma opção válida!")
    nivel = input("Escolha a dificuldade: ").strip()

if nivel == "1":
    tentativas = 10
elif nivel == "3":
    tentativas = 5
else:
    tentativas = 7

numsecreto = random.randint(1, 100)
numproibido = random.randint(1, 100)

print("Adivinhe o número secreto!")

while numproibido == numsecreto:
    numproibido = random.randint(1, 100)

inicio = time.time()

while tentativas > 0:
    try:
        palpite = int(input("Digite seu palpite: "))
    except ValueError:
        print("Digite um número inteiro válido!")
        continue

    if not 1 <= palpite <= 100:
        print("Digite um número entre 1 e 100!")
        continue

    if palpite == numproibido:
        print("Você digitou o número proibido!")
        print("Fim de jogo!")
        break

    elif palpite < numsecreto:
        print("O número secreto é maior!")
        tentativas = tentativas - 1

    elif palpite > numsecreto:
        print("O número secreto é menor!")
        tentativas = tentativas - 1

    else:
        print(f"Parabéns, {nome}! Você acertou o número secreto!")
        break

else:
    print(f"Suas tentativas acabaram! O número secreto era {numsecreto}")

fim = time.time()
tempo = fim - inicio

print(f"Você jogou durante {tempo:.2f} segundos!")
