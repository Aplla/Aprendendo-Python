# Faça um programa no qual o usuário digita um número e o programa calcula a raiz quadrada desse número.

import math

print("Calculadora de raiz quadrada.\n")

num = int(input("Digite o número: "))

sqrt = math.sqrt(num)

print(f"O resultado da raiz quadrada de {num} é {sqrt}")
