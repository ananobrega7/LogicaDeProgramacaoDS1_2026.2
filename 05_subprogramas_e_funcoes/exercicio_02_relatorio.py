def calcular_custo_transporte(distancia_km, consumo_kml, preco_combustivel):
    return (distancia_km / consumo_kml) * preco_combustivel

def calcular_custo_alimentacao(qtd_pessoas, dias, diaria_alimentacao):
    return qtd_pessoas * dias * diaria_alimentacao

distancia_km = float(input("Digite a distância da viagem em km: "))
consumo_kml = float(input("Digite o consumo do veículo (km/l): "))
preco_combustivel = float(input("Digite o preço do combustível: R$ "))

qtd_pessoas = int(input("Digite a quantidade de pessoas: "))
dias = int(input("Digite a quantidade de dias: "))
diaria_alimentacao = float(input("Digite o custo diário de alimentação por pessoa: R$ "))

custo_transporte = calcular_custo_transporte(
    distancia_km, consumo_kml, preco_combustivel
)

custo_alimentacao = calcular_custo_alimentacao(
    qtd_pessoas, dias, diaria_alimentacao
)

custo_total = custo_transporte + custo_alimentacao

print(f"Custo do transporte: R$ {custo_transporte:.2f}")
print(f"Custo da alimentação: R$ {custo_alimentacao:.2f}")
print(f"Custo total da viagem: R$ {custo_total:.2f}")