X = int(input("Digite o valor de X: "))
Y = int(input("Digite o valor de Y: "))

for numero in range(X, Y + 1):
    if numero % 5 == 2 or numero % 5 == 3:
        print(numero)
