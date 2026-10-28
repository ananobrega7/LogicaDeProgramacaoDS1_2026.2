soma = 0
numeros = []

numero = int(input("Digite um número inteiro (0 para parar): "))

while numero != 0:
    numeros.append(numero)
    soma += numero

    numero = int(input("Digite outro número inteiro (0 para parar): "))

print("Números digitados:", numeros)
print("Soma:", soma)

