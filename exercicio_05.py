# Questao 1 professor Caio
numero = int(input("Digite um número inteiro da tabuada: "))

print(f"\nTabuada do {numero}")
print("-" * 20)

for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i:2} = {resultado}")

print("-" * 20)

# Questao 2 professor Caio
numero = int(input("Digite um número inteiro: "))

fatorial = 1
for i in range(1, numero + 1):
    fatorial *= i
print(f"\nO fatorial de {numero} é {fatorial}")

print("-" * 20)

# Questao 3 professor Caio

# Função para verificar se um número é primo
def eh_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

entrada = input("Digite números inteiros separados por espaço: ")
# Converte a entrada para uma lista de inteiros
numeros = list(map(int, entrada.split()))

# Filtra apenas os números primos
primos = [n for n in numeros if eh_primo(n)]
print("-" * 20)

# Questao 4 professor Caio

# Exibe os números primos
print("\nNúmeros primos na sequência:")
if primos:
    print(*primos)
else:
    print("Nenhum número primo encontrado.")
    print("-" * 30 )
# questao 5 professor Caio

entrada = input("Digite números inteiros separados por espaço: ")

# Converte a entrada para uma lista de inteiros
numeros = list(map(int, entrada.split()))

# Filtra apenas os ímpares
impares = [n for n in numeros if n % 2 != 0]

# Exibe os números ímpares
print("\nNúmeros ímpares na sequência:")
if impares:
    print(*impares)
else:
    print("Nenhum número ímpar encontrado.")

# Lê a sequência de números
entrada = input("Digite números inteiros separados por espaço: ")

# Converte para lista de inteiros
numeros = list(map(int, entrada.split()))

# Conta os números negativos
qtd_negativos = sum(1 for n in numeros if n < 0)

# Exibe o resultado
print(f"\nQuantidade de números negativos: {qtd_negativos}")
print("-" * 30 )

# questao 6 professor Caio

import random
numero_secreto = random.randint(1, 100)

print("🎯 Jogo de Adivinhação 🎯")
print("Tente adivinhar o número entre 1 e 100.")

tentativas = 0

while True:
    # Lê a tentativa do jogador
    palpite = int(input("Digite seu palpite: "))
    tentativas += 1

    if palpite < numero_secreto:
        print("📉 O número é MAIOR que isso!")
    elif palpite > numero_secreto:
        print("📈 O número é MENOR que isso!")
    else:
        print(f"Parabéns! Você acertou o número {numero_secreto} em {tentativas} tentativas.")
        break
print("-" * 30 )

# questao 7 professor Caio

import string
frase = input("Digite uma frase: ")

vogais = "aeiouAEIOU"

contador = 0

for letra in frase:
    if letra in vogais:
        contador += 1

print(f"\nA frase contém {contador} vogais.")
print("-" * 30 )
