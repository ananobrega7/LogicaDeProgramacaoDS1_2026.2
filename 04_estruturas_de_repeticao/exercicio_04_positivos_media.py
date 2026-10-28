contador = 0
soma = 0

for i in range(6):
    numero = float(input("Digite um valor: "))

    if numero > 0:
        contador += 1
        soma += numero

media = soma / contador

print("Quantidade de positivos:", contador)
print(f"Média: {media:.1f}")
