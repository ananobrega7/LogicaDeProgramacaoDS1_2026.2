codigo = int(input("Digite o código do item: "))
quantidade = int(input("Digite a quantidade: "))
preco = float(input("Digite o preço: "))

if codigo == 1:
    preco = 4.00
elif codigo == 2:
    preco = 4.50
elif codigo == 3:
    preco = 5.00
elif codigo == 4:
    preco = 2.00
elif codigo == 5:
    preco = 1.50
else:
    print("codigo invalido")
    exit()

total = preco * quantidade
print(f"Total: R$ {total:.2f}")
