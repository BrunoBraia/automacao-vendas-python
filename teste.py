import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from fpdf import FPDF  # pip install fpdf

# ==========================
# Arquivo CSV
# ==========================
CSV_FILE = "vendas.csv"

# ==========================
# Ler CSV
# ==========================
df = pd.read_csv(CSV_FILE, sep=";", encoding="latin1", decimal=",")
df["Total"] = df["Quantidade"] * df["Preço"]
print(df)
print("Faturamento total:", df["Total"].sum())

# ==========================
# Salvar Excel com data
# ==========================
hoje = datetime.now().strftime("%Y-%m-%d")
excel_file = f"relatorio_vendas_{hoje}.xlsx"
df.to_excel(excel_file, index=False)

# ==========================
# Criar gráfico
# ==========================
plt.figure(figsize=(8, 6))
df.groupby("Produto")["Total"].sum().plot(kind="bar", color="skyblue")
plt.title("Vendas por Produto", fontsize=16)
plt.ylabel("Valor em R$", fontsize=12)
plt.xlabel("Produto", fontsize=12)
plt.subplots_adjust(bottom=0.25)
grafico_file = f"grafico_vendas_{hoje}.png"
plt.savefig(grafico_file, dpi=300)
plt.show()

# ==========================
# Gerar PDF com gráfico
# ==========================
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", "B", 16)
pdf.cell(0, 10, f"Relatório de Vendas - {hoje}", 0, 1, "C")

pdf.set_font("Arial", "", 12)
for index, row in df.iterrows():
    pdf.cell(
        0, 10, f"{row['Produto']}: {row['Quantidade']} x {row['Preço']} = {row['Total']}", 0, 1)

pdf.image(grafico_file, x=10, y=None, w=180)
pdf_file = f"relatorio_vendas_{hoje}.pdf"
pdf.output(pdf_file)
print(f"PDF gerado: {pdf_file}")
print(f"Excel gerado: {excel_file}")
print("Tudo pronto para enviar ao cliente!")
