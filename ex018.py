# Faça um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo.
from math import radians, sin, cos, tan
angulo = float(input("Digite o valor do ângulo: "))
radiano = radians(angulo)
print(f"O valor do ângulo é de {angulo:.2f}\n o resultado do seno é de {sin(radiano):.2f}\n o resultado do cosseno é de {cos(radiano):.2f}\n o resultado do tangente é de {tan(radiano):.2f}")