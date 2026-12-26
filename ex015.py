# Escreva um programa que pergunta a quantidade de Km percorridos por um carro alugado e a quantidade de dias pelos quais ele foi alugado. Calcule o preço a pagar, sabendo que o carro custa R$60 por dia e R$0,15 por Km rodado.
dias = int(input("Digite quantos dias o cliente ficou com o carro: "))
quilometros = float(input("Digite os Km percorridos com o carro: "))
custo_diaria = dias * 60
custo_quilometragem = quilometros * 0.15
soma = custo_diaria + custo_quilometragem
print(f"Os dias que o carro ficou alugado foi de {dias}\n e os quilômetros percorrido com o carro foi de {quilometros:.2f}\n O valor total a pagar do aluguel do carro foi de {soma:.2f}")