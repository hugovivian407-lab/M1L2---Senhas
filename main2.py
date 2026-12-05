import random

# Gerar número secreto
numero = random.randint(1, 20)

# Dar 5 tentativas
for i in range(5):
    tentativa = int(input("Tentativa " + str(i + 1) + ": Adivinhe o número de 1 a 20: "))

    if tentativa == numero:
        print("Parabéns! Você acertou!")
        break

    elif tentativa < numero:
        print("O número secreto é maior.")

    else:
        print("O número secreto é menor.")

else:
    print("Não há mais tentativas.")
    print("O número secreto era", numero)
