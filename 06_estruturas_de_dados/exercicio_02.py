cidades = ("Tianguá", "São Benedito")

try:
    cidades[1] = "Nova Cidade"

except TypeError:
        print("Erro: Tuplas são imutáveis. Não é possível alterar elementos após a criação.")