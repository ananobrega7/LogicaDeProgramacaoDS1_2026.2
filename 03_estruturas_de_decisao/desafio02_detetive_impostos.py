faturamento = float(input("Informe o faturamento anual: "))
if faturamento > 100000:
    taxa = faturamento * 0.15
elif faturamento > 50000:
    taxa = faturamento * 0.10
elif faturamento > 0:
    taxa = faturamento * 0.05
print(f"Taxa calculada: R${taxa:.2f}")