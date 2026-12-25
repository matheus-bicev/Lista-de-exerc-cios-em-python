# Faça um programa que leia a largura e a altura de uma parede em metros, cacule a sua área e a quantidade de tina necessário para pintá-la, de tinta, pinta uma área de 2m ao quadrado.
largura = float(input("Digite o valor da largura da parede: "))
altura = float(input("Digite o valor da altura da parede: "))
area = largura * altura
litros_necessarios = area / 2
print(f"O valor da área é de {area}m²\n e a quantidade de tinta necessária para pintar a parede é de {litros_necessarios} litros")