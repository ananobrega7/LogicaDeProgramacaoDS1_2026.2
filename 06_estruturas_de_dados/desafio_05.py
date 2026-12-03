inventario = ["Microscópio", "Luvas", "Proveta", "Luvas", "Microscópio", "Béquer"]

itens_unicos = set(inventario)

print("Itens únicos do inventário:", itens_unicos)

laboratorio = {
    "Microscópio": 5,
    "Luvas": 20,
    "Proveta": 10,
    "Béquer": 8
}

print("Quantidade de microscópios:", laboratorio.get("Microscópio"))
print("Quantidade de termômetros:", laboratorio.get("Termômetro", "Item não encontrado!"))