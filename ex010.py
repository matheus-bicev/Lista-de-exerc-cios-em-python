# Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos dólares ela pode comprar.
# Considere US$1.00 = R$3.27
carteira = float(input("Digite o valor que tem na carteira: "))
quantos_dolares = carteira / 3.27
print(f"O valor que a pessoa tem na carteira é de {carteira:.2f}\n e com ess valor ele pode comprar isso de dólares {quantos_dolares:.2f}")