import kagglehub
import pandas as pd
from pathlib import Path

# Baixar dataset pela API do Kaggle
path = kagglehub.dataset_download("rohitsahoo/sales-forecasting")

# Criar pasta de relatórios
pasta_relatorios = Path("relatorios")
pasta_relatorios.mkdir(exist_ok=True)

# Ler arquivo CSV
arquivo_csv = Path(path) / "train.csv"
df = pd.read_csv(arquivo_csv)

# Indicadores principais
faturamento_total = df["Sales"].sum()
quantidade_pedidos = df["Order ID"].nunique()
ticket_medio = faturamento_total / quantidade_pedidos

# Criar resumo
resumo = pd.DataFrame({
    "Indicador": [
        "Faturamento Total",
        "Quantidade de Pedidos",
        "Ticket Médio"
    ],
    "Valor": [
        faturamento_total,
        quantidade_pedidos,
        ticket_medio
    ]
})

# Análises
vendas_categoria = df.groupby("Category")["Sales"].sum().reset_index()
vendas_regiao = df.groupby("Region")["Sales"].sum().reset_index()

top_produtos = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .reset_index()
    .sort_values(by="Sales", ascending=False)
    .head(10)
)

# Salvar relatório em Excel
arquivo_saida = pasta_relatorios / "relatorio_vendas.xlsx"

with pd.ExcelWriter(arquivo_saida, engine="openpyxl") as writer:
    resumo.to_excel(writer, sheet_name="Resumo", index=False)
    vendas_categoria.to_excel(writer, sheet_name="Vendas por Categoria", index=False)
    vendas_regiao.to_excel(writer, sheet_name="Vendas por Regiao", index=False)
    top_produtos.to_excel(writer, sheet_name="Top 10 Produtos", index=False)

print("Relatório gerado com sucesso!")
print(f"Arquivo salvo em: {arquivo_saida}")