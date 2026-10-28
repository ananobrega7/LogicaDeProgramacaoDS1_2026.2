def calcular_preco_final(preco_base, taxa_desc, taxa_imp):
    desconto = preco_base * taxa_desc
    preco_com_desconto = preco_base - desconto
    imposto = preco_com_desconto * taxa_imp
    preco_final = preco_com_desconto + imposto

    return preco_final

def exibir_relatorio_item(numero_item, preco_final):
    print(f"Item {numero_item}: R$ {preco_final:.2f}")

preco1 = calcular_preco_final(100.00, 0.10, 0.08)
preco2 = calcular_preco_final(250.00, 0.15, 0.10)
preco3 = calcular_preco_final(80.00, 0.05, 0.12)

exibir_relatorio_item(1, preco1)
exibir_relatorio_item(2, preco2)
exibir_relatorio_item(3, preco3)