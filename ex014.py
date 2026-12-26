# Escreva um programa que converte uma temperatura digitada em C E converta para F.
temperatura = float(input("Digite o valor da temperatura em graus celsius: "))
multiplicacao = temperatura * 9
divisao = multiplicacao / 5
soma = divisao + 32
soma_kelvin = temperatura + 273.15
print(f"a temperatura em graus celsius é de {temperatura}\n e o valor convertido dela para fahrenheit é de {soma:.2f}\n e o valor convertido dela para kelvin é de {soma_kelvin:.2f} ")