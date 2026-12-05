# 1. Triângulo de asteriscos
for i in range(1, 6):
    print("*" * i)

# 2. Nome dentro de uma moldura
nome = input("Digite um nome: ")
print("*" * (len(nome) + 2))
print("*" + nome + "*")
print("*" * (len(nome) + 2))
