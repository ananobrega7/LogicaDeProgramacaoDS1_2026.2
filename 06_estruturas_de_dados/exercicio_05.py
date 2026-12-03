alunos = [
    ["Ana", 7.5, 8.0],
    ["Bruno", 5.0, 6.0],
    ["Carla", 9.0, 9.5]
]
for aluno in alunos:
    nome = aluno[0]
    nota1 = aluno[1]
    nota2 = aluno[2]
    media = (nota1 + nota2) / 2

    if media >= 6.0:
        situacao = "Aprovado"
    else:
        situacao = "Prova Final"

    print(f"Aluno: {nome} | Média: {media:.1f} | Situação: {situacao}")