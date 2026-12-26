# O mesmo professor do desafio anterior quer sortear a ordem de apresentação de trabalhos dos alunos. Faça um programa que leia um nome dos quatro alunos e mostre a ordem sorteada.
from random import shuffle
nome_1 = input("Digite o nome do 1 aluno: ")
nome_2 = input("Digite o nome do 2 aluno: ")
nome_3 = input("Digite o nome do 3 aluno: ")
nome_4 = input("Digite o nome do 4 aluno: ")
saquinho = [nome_1, nome_2, nome_3, nome_4]
shuffle(saquinho)
print(f"A ordem de apresentação sorteada é de {saquinho}")