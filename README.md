# Automação de Relatórios de Vendas - Python

## Descrição
Script que:
- Lê CSV de vendas
- Calcula total por produto
- Gera gráfico de vendas
- Salva relatório em Excel e PDF

## Requisitos
- Python 3.x
- pandas, matplotlib, fpdf

Instalação:
pip install pandas matplotlib fpdf


## Uso
1. Coloque o arquivo `vendas.csv` na mesma pasta.
2. Rode o script:


python vendas_freela.py


## Resultado
- `relatorio_vendas_YYYY-MM-DD.xlsx` → Excel com dados e total  
- `grafico_vendas_YYYY-MM-DD.png` → gráfico de barras  
- `relatorio_vendas_YYYY-MM-DD.pdf` → PDF com dados e gráfico