idade = int(input("Digite a idade: "))

if idade < 12:
    tipo = "Infantil"
    valor = 50.00

elif idade >= 60:
    tipo = "Melhor Idade"
    valor = 0.00

else:
    tipo = "Integral"
    valor = 100.00

print(f"Tipo de bilhete: {tipo}")
print(f"Valor final: R$ {valor:.2f}")
