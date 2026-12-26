# Um professor quer sortear um dos seus quatro alunos para apagar o quadro. Faça um programa que ajude ele, lendo o nome deles e escrevendo o nome do escolhido.
from random import choice
nome_1 = input("Digite o nome do aluno 1: ")
nome_2 = input("Digite o nome do aluno 2: ")
nome_3 = input("Digite o nome do aluno 3: ")
nome_4 = input("Digite o nome do aluno 4: ")
saquinho = [nome_1, nome_2, nome_3, nome_4]
print(f"O aluno escolhido para apagar o quadro e o {choice(saquinho)}")