valor_consumido = float(input("Digite o valor total consumido em R$: "))
taxa_servico = valor_consumido * 0.10
valor_final = valor_consumido + taxa_servico

print(f"valor consumido: R$ {valor_consumido:.2f}")
print(f"taxa de serviço (10%):R$ {taxa_servico:.2f}")
print(f"valor final da conta: R$ {valor_final:.2f}")
