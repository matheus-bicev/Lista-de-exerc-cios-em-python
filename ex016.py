# Crie um programa que leia um número real qualquer pelo teclado e mostre na tela a sua porção inteira.
from math import trunc
numero_real = float(input("Digite um número real: "))
print(f"O valor do número real é de {numero_real}\n a porção inteira desse número é de {trunc(numero_real)}")