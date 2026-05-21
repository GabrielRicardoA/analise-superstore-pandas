# 📊 Análise de Dados - Sample Superstore

Projeto de análise exploratória de dados utilizando Python, Pandas e Matplotlib com o dataset **Sample Superstore**.

O objetivo do projeto é analisar vendas, lucro, descontos, produtos, categorias e regiões através da criação de KPIs e visualizações gráficas.

---

# 🚀 Objetivos do Projeto

- Praticar análise de dados com Python
- Desenvolver KPIs de negócio
- Trabalhar com agrupamentos e agregações
- Criar visualizações com Matplotlib
- Melhorar organização de projetos de dados
- Desenvolver raciocínio analítico

---

# 🛠️ Tecnologias Utilizadas

- Python
- Pandas
- Matplotlib

---

# 📁 Estrutura do Projeto

```bash
analise-superstore-pandas/
├── data/
│   └── raw/
│       └── Sample-Superstore.csv
├── images/
├── src/
│   └── analise_superstore.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 📂 Dataset

O dataset utilizado foi o **Sample Superstore**.

Ele contém informações sobre:

- pedidos
- clientes
- produtos
- categorias
- regiões
- vendas
- lucro
- descontos

---

# 📈 KPIs Analisadas

## 📌 KPIs Gerais

- Faturamento total
- Lucro total
- Quantidade de itens vendidos
- Número total de pedidos
- Ticket médio

---

## 📌 Produtos e Categorias

- Top 10 produtos por faturamento
- Categorias com maior faturamento
- Subcategorias mais lucrativas
- Produtos com prejuízo

---

## 📌 Clientes e Regiões

- Clientes com maior número de pedidos
- Regiões com maior faturamento
- Estados com maior lucro
- Cidades com maior lucro

---

## 📌 Descontos

- Relação entre desconto e lucro
- Média de desconto por categoria

---

## 📌 Análise Temporal

- Faturamento por mês
- Lucro por mês

---

# 📊 Visualizações Criadas

O projeto possui gráficos de:

- barras
- barras horizontais
- linha
- dispersão (scatter)

Com personalizações como:

- figsize
- grid
- títulos
- labels
- rotação de eixo
- marcadores

---

# 📸 Visualizações do Projeto

## 📈 Faturamento por mês

![Faturamento por mês](images/faturamento_por_mes.png)

---

## 💰 Lucro por mês

![Lucro por mês](images/lucro_por_mes.png)

---

## 🏆 Top 10 produtos por faturamento

![Top produtos](images/top_10_produtos.png)

---

## 📊 Categorias com maior faturamento

![Categorias](images/Categorias_que_mais_vendem_no_sentido_de_faturamento.png)

---

## 📦 Subcategorias mais lucrativas

![Subcategorias](images/Subcategorias_mais_lucrativas.png)

---

## 🌎 Regiões com maior faturamento

![Regiões](images/Regioes_com_maior_faturamento.png)

---

## 💸 Relação entre desconto e lucro

![Desconto vs Lucro](images/desconto_vs_lucro.png)

---

# 🔍 Principais Insights

- Algumas categorias possuem alto faturamento mas menor margem de lucro.
- Descontos elevados impactam negativamente o lucro médio.
- Existem produtos que geram prejuízo mesmo apresentando vendas.
- Algumas regiões concentram maior parte do faturamento.
- O faturamento e o lucro apresentam variações relevantes ao longo dos meses.

---

# ▶️ Como Executar

Clone o repositório:

```bash
git clone git@github.com:GabrielRicardoA/analise-superstore-pandas.git
```

Entre na pasta do projeto:

```bash
cd analise-superstore-pandas
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute o projeto:

```bash
python src/analise_superstore.py
```
---

# 📚 Aprendizados

Durante o projeto foram praticados conceitos importantes como:

- leitura de arquivos CSV
- tratamento de dados
- renomeação de colunas
- agrupamentos com `groupby`
- agregações com `agg`
- ordenação com `sort_values`
- uso de `reset_index`
- análise temporal
- criação de KPIs
- visualização de dados com Matplotlib

---

# 👨‍💻 Autor

Gabriel Araújo

