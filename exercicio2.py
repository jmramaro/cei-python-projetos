vendas = [120, 150, 90, 200, 180]
meta = 150

for valor in vendas:
    if valor >= meta:
        print(f"Venda de {valor} € -> Meta atingida!")
    else:
        print(f"Venda de {valor} € -> Abaixo da meta.")
