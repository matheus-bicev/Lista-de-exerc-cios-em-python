# Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triãngulo retãngulo, calcule e mostre o comprimento da hipotenusa.
from math import hypot
cateto_oposto = float(input("Digite o valor do cateto oposto: "))
cateto_adjacente = float(input("Digite o valor do cateto adjacente: "))
print(f"O valor do cateto oposto é de {cateto_oposto}\n é o valor do cateto adjacente é de {cateto_adjacente}\n e o valor da hipotenusa é de {hypot(cateto_oposto, cateto_adjacente)}")