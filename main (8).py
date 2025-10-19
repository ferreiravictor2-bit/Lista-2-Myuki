N1 = float(input("Digite a primeira nota: "))
N2 = float(input("Digite a segunda nota: "))

media = (N1 + N2) / 2

if media >= 6.0:
    print("Aluno aprovado com media:", media)
else:
    exame = float(input("Digite a nota de exame: "))
    media_final = (media + exame) / 2

    if media_final >= 5.0: 
        print("Aluno aprovado em exame com nota de exame:", exame, "e media final:", media_final)
    else:
        print("Aluno reprovado com nota de exame:", exame, "e media final:", media_final)