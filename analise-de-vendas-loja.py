import pandas as pd

print("=== Análise de Vendas ===")

# 1. Criar dataset de exemplo (em um cenário real, você leria com pd.read_csv)
dados = {
    "Data": pd.date_range(start="2024-01-01", periods=12, freq="M"),
    "Produto": ["Notebook", "Celular", "Tablet", "Fone", "Monitor", "Notebook",
                "Celular", "Tablet", "Fone", "Monitor", "Notebook", "Celular"],
    "Vendas": [1500, 2300, 800, 300, 1200, 2000, 2500, 900, 400, 1400, 1800, 2700],
    "Quantidade": [3, 5, 2, 10, 4, 4, 6, 2, 12, 5, 3, 8]
}

df = pd.DataFrame(dados)

# 2. Exibir primeiras linhas
print("\nPrimeiras linhas do DataFrame:")
print(df.head())

# 3. Estatísticas gerais
print("\n--- Estatísticas ---")
print(df.describe())

# 4. Produto mais vendido em valor total
df["Valor_Total"] = df["Vendas"] * df["Quantidade"]
produto_top = df.groupby("Produto")["Valor_Total"].sum().sort_values(ascending=False).head(1)
print("\nProduto mais lucrativo:")
print(produto_top)

# 5. Filtrar vendas acima de R$2000
vendas_altas = df[df["Vendas"] > 2000]
print("\nVendas acima de R$2000:")
print(vendas_altas)

# 6. Média de vendas por produto
media_produto = df.groupby("Produto")["Vendas"].mean()
print("\nMédia de vendas por produto:")
print(media_produto)

# 7. Ordenar por valor total
df_ordenado = df.sort_values(by="Valor_Total", ascending=False)
print("\nOrdenado por valor total:")
print(df_ordenado)
