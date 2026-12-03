equipe = {
    "12345": "Engenheiro Ambiental",
    "67890": "Biologo",
    "54321": "Geografo"
}

matricula = input("Digite a matrícula do membro da equipe: ")
print(f"O cargo do membro com matrícula {matricula} é: {equipe.get(matricula, 'Matrícula não encontrada')}")
