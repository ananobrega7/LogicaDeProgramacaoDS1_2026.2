contador = 0

for i in range(5):
    numero = int(input("Digite um número inteiro: "))

    if numero % 2 == 0:
        contador += 1

print("Quantidade de números pares:", contador)
