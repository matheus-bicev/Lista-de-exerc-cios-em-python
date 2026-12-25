# Escreva um programa que leia um valor em metros e o exiba convertido em centímetros e milímetros.
metros = float(input("Digite o valor em metros: "))
centimetros = metros * 100
milimetros = metros * 1000
quilometros = metros / 1000
decimetros = metros * 10
print(f"O valor de metros é {metros}, o valor do metro em centímetros é de {centimetros},\n o valor do metro em milímetros é de {milimetros},\n o valor do metro em quilômetros é de {quilometros},\n o valor do metro em decimetros é de {decimetros}")
