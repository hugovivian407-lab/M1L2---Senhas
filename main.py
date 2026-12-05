
import random

# 1. Caracteres que podem aparecer na senha
caracteres = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

# 2. Pedir o comprimento da senha
comprimento = int(input("Quantos caracteres você quer na senha? "))

# 3. Criar a variável da senha
senha = ""

# 4. Escolher caracteres aleatórios
for i in range(comprimento):
    senha = senha + random.choice(caracteres)

# 5. Exibir a senha
print("Sua senha gerada é:", senha)
