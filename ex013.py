# faça um algoritmo que leia o salário de um funcionário e mostre seu novo salário, com 15% de aumento.
salario = float(input("Digite o valor do sala´rio do funcionário: "))
multiplicacao = salario * 15
divisao = multiplicacao / 100
soma = salario + divisao
print(f"O salário do funcionário antes do aumento é de {salario:.2f}\n é o novo salário dele com aumento de 15% é de {soma:.2f}")
