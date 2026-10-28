
total_inscritos = 0

def inscrever_aluno(quantidade):
    global total_inscritos
    total_inscritos += quantidade

print("Total antes:", total_inscritos)

inscrever_aluno(5)

print("Total depois:", total_inscritos)

