# Crie um algoritmo que leia um número e mostra o seu dobro, triplo e raiz quadrada.
numero = int(input("Digite um número: "))
dobro = numero * 2
triplo = numero * 3
raiz_quadrada = numero**(1/2)
print(f"O dobro de {numero} é igual a {dobro}, o triplo de {numero} é igual a {triplo},\n a raiz quadrada de {numero} é igual a {raiz_quadrada:.2f}")