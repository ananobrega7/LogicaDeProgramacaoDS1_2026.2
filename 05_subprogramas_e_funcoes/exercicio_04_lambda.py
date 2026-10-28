desconto = lambda valor: valor * 0.85

preco = float(input("Digite o valor do produto: R$ "))
print(f"Valor com desconto: R$ {desconto(preco):.2f}")