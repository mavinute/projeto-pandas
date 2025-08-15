import pandas as pd
import matplotlib.pyplot as plt

# 1. Ler o arquivo CSV
df = pd.read_csv("dados_vendas.csv", parse_dates=["data_venda"])

# 2. Criar coluna de receita total
df["receita_total"] = df["quantidade"] * df["preco_unitario"]

# 3. Estatísticas básicas
print("\n📊 Estatísticas Descritivas:")
print(df.describe())

# 4. Agrupar receita por categoria
receita_por_categoria = df.groupby("categoria")["receita_total"].sum().sort_values(ascending=False)
print("\n💰 Receita Total por Categoria:")
print(receita_por_categoria)

# 5. Produto mais vendido em quantidade
produto_top = df.groupby("produto")["quantidade"].sum().sort_values(ascending=False)
print("\n🏆 Produtos mais vendidos:")
print(produto_top)

# 6. Gráfico de receita por categoria
plt.figure(figsize=(8, 5))
receita_por_categoria.plot(kind="bar", color="skyblue")
plt.title("Receita Total por Categoria")
plt.ylabel("Receita (R$)")
plt.xlabel("Categoria")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 7. Gráfico de vendas ao longo do tempo
plt.figure(figsize=(8, 5))
df.groupby("data_venda")["receita_total"].sum().plot(marker="o", color="orange")
plt.title("Receita ao Longo do Tempo")
plt.ylabel("Receita (R$)")
plt.xlabel("Data da Venda")
plt.grid(True)
plt.tight_layout()
plt.show()