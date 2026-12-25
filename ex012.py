# Faça um algoritmo que leia o preço de produto e mostre seu novo preço, com 5% de desconto
preco = float(input("Digite o preço do produto: "))
calculo = preco * 5 / 100
novo = preco - calculo
print(f"O preço do produto antes do desconto é de {preco:.2f}, é o novo preço com desconto de 5% é de {novo:.2f}")