# Desenvolve um programa que leia as duas notas de um aluno, cacule e mostra a sua média.
nota_1 = float(input("Digite uma nota: "))
nota_2 = float(input("Digite outra nota: "))
media = (nota_1 + nota_2) / 2
print(f"A primeira nota do aluno é {nota_1}, a segunda nota do aluno é {nota_2},\n e a média do aluno é {media:.1f}")