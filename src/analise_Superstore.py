# %%
# =========================
# IMPORTS
# =========================
import pandas as pd
import matplotlib.pyplot as plt

# %%
# =========================
# LEITURA DOS DADOS
# =========================
df = pd.read_csv("../data/raw/Sample-Superstore.csv",encoding="latin1")
df.head(5)

# %%
df.columns = [
    "ID_da_Linha","ID_do_Pedido",
    "Data_do_Pedido","Data_do_Envio",
    "Modo_de_Envio","ID_do_Cliente",
    "Nome_do_Cliente","Segmento",
    "País","Cidade","Estado","Código_Postal",
    "Região","ID_do_Produto","Categoria",
    "Subcategoria","Nome_do_Produto",
    "Vendas","Quantidade",
    "Desconto","Lucro"
]
df.head(5)

# %%
#Faturamento Total
faturamento_total = df["Vendas"].sum()
faturamento_total

# %%
#Lucro Total
lucro_total = df["Lucro"].sum()
lucro_total

# %%
#Quantidade de itens vendidos
quantidade_de_itens_vendidos = df['Quantidade'].sum()
quantidade_de_itens_vendidos

# %%
#numero de vendas
numero_de_vendas = df["ID_do_Pedido"].nunique()
numero_de_vendas
#%%
# %#Ticket médio
#média de vendas por pedido
# faturamento_total/numero de vendas

ticket_medio = faturamento_total/numero_de_vendas
ticket_medio

# %%

#Top 10 produtos por faturamento
top_10_produtos = df.groupby(by=["Nome_do_Produto"]).agg({"Vendas":"sum"})
top_10_produtos = top_10_produtos.sort_values(by="Vendas",ascending=False).head(10)
top_10_produtos = top_10_produtos.reset_index()
top_10_produtos


plt.figure(figsize=(10,6))
plt.barh(top_10_produtos["Nome_do_Produto"],top_10_produtos["Vendas"])
plt.title("Top 10 produtos por faturamento")
plt.xlabel("Faturamento")
plt.ylabel("Nome do Produto")
plt.grid(axis="x",alpha=0.3)
plt.tight_layout()
plt.savefig("../images/top_10_produtos.png")
plt.show()



# %%
#Categorias que mais vendem no sentido de faturamento
top_categorias = df.groupby("Categoria").agg({"Vendas":"sum"})
top_categorias = top_categorias.sort_values(by="Vendas",ascending=False).head(10)
top_categorias = top_categorias.reset_index()
top_categorias

plt.figure(figsize=(8,4))
plt.bar(top_categorias["Categoria"],top_categorias["Vendas"])
plt.title("Categorias que mais vendem no sentido de faturamento")
plt.xlabel("Categorias",color="purple")
plt.ylabel("Faturamento",color="purple")
plt.grid(axis="y",alpha=0.3)
plt.tight_layout()
plt.savefig("../images/Categorias_que_mais_vendem_no_sentido_de_faturamento.png")
plt.show()



# %%
#Subcategorias mais lucrativas
top_10_subcategorias = df.groupby(by="Subcategoria").agg({"Lucro":"sum"})
top_10_subcategorias = top_10_subcategorias.sort_values(by="Lucro",ascending=False).head(10)
top_10_subcategorias = top_10_subcategorias.reset_index()


plt.figure(figsize=(10,5))
plt.barh(top_10_subcategorias["Subcategoria"],top_10_subcategorias["Lucro"],color="green")
plt.title("Subcategorias mais lucrativas")
plt.xlabel("Lucro")
plt.ylabel("Subcategoria")
plt.grid(axis="x",alpha=0.3)
plt.tight_layout()
plt.savefig("../images/Subcategorias_mais_lucrativas.png")
plt.show()


# %%
#Clientes que mais compram no sentido de pedidos 
clientes_mais_compram = (
    df.groupby("Nome_do_Cliente")["ID_do_Pedido"]
      .nunique()
      .sort_values(ascending=False)
)

clientes_mais_compram.head(10)
#%%
#Regiões com maior faturamento
regioes_com_maior_faturamento= df.groupby(by="Região").agg({"Vendas":"sum"}).sort_values(by="Vendas",ascending=False)
regioes_com_maior_faturamento = regioes_com_maior_faturamento.reset_index()
regioes_com_maior_faturamento

plt.figure(figsize=(8,4))
plt.bar(regioes_com_maior_faturamento["Região"],regioes_com_maior_faturamento["Vendas"])
plt.title("Regiões com maior faturamento")
plt.xlabel("Regiões")
plt.ylabel("Faturamento")
plt.grid(axis="y",alpha=0.3)
plt.tight_layout()
plt.savefig("../images/Regioes_com_maior_faturamento.png")
plt.show()


# %%
#Estados com maior lucro
estados_com_maior_lucro =df.groupby(by="Estado").agg({"Lucro":"sum"}).sort_values(by="Lucro",ascending=False)
estados_com_maior_lucro.head(10)
# %%
#Cidades com maior lucro
cidades_com_maior_lucro =df.groupby(by="Cidade").agg({"Lucro":"sum"}).sort_values(by="Lucro",ascending=False)
cidades_com_maior_lucro.head(10)
# %%
#Produtos com prejuízo
produtos_com_prejuizo = df.groupby("ID_do_Produto").agg({"Lucro":"sum"}).sort_values(by="Lucro")#agrupo por id do produto e somo lucro
filtro = (produtos_com_prejuizo["Lucro"]< 0) & (produtos_com_prejuizo["Lucro"].notna())
produtos_com_prejuizo[filtro].head(10)



# %%
# RELAÇÃO ENTRE DESCONTO E LUCRO
#Ver ate onde o desconto pode prejudicar

relacao_desconto_lucro = (

    # Agrupa os dados por desconto

    df.groupby("Desconto")

      # Cria métricas para cada nível de desconto
      .agg(

          # Lucro médio por venda
         
          lucro_medio=("Lucro", "mean"),

          # Lucro total acumulado

          lucro_total=("Lucro", "sum"),

          # Soma do faturamento total
          vendas_totais=("Vendas", "sum"),

          # Quantidade de pedidos únicos
          quantidade_vendas=("ID_do_Pedido", "nunique")
      )

      
      .sort_index()
)
relacao_desconto_lucro = relacao_desconto_lucro.reset_index()
relacao_desconto_lucro


plt.figure(figsize=(8,5))
plt.scatter(relacao_desconto_lucro["Desconto"],relacao_desconto_lucro["lucro_medio"])
plt.title("RELAÇÃO ENTRE DESCONTO E LUCRO")
plt.xlabel("Desconto",color="red")
plt.ylabel("Lucro médio",color="green")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("../images/desconto_vs_lucro.png")
plt.show()

#%%
#Faturamento por mês

df["Data_do_Pedido"] = pd.to_datetime(df["Data_do_Pedido"], errors='coerce')

df["Mes_do_pedido"] = df["Data_do_Pedido"].dt.month_name(locale="pt_BR.utf-8")

df["Numero_do_mes"] = df["Data_do_Pedido"].dt.month

faturamento_por_mes = (df.groupby(["Numero_do_mes","Mes_do_pedido"])
                       .agg({"Vendas":"sum"}).sort_values(by="Numero_do_mes").reset_index())
faturamento_por_mes


plt.figure(figsize=(10,5))
plt.plot(faturamento_por_mes["Mes_do_pedido"],faturamento_por_mes["Vendas"],color="blue",marker='o')
plt.title("Faturamento por mês")
plt.xlabel("Meses")
plt.ylabel("Faturamento")
plt.xticks(rotation=45)
plt.grid(axis="y",alpha=0.3)
plt.tight_layout()
plt.savefig("../images/faturamento_por_mes.png")
plt.show()

#%%

# Lucro por mês
lucro_por_mes = (
    df.groupby(["Numero_do_mes", "Mes_do_pedido"])
      .agg({"Lucro": "sum"})
      .sort_values(by="Numero_do_mes")
      .reset_index()
)

lucro_por_mes


plt.figure(figsize=(10,5))
plt.plot(lucro_por_mes["Mes_do_pedido"],lucro_por_mes["Lucro"],color="green",marker='o')
plt.title("Lucro por mês")
plt.xlabel("Meses")
plt.ylabel("Lucro")
plt.xticks(rotation=45)
plt.grid(axis="y",alpha=0.3)
plt.tight_layout()
plt.savefig("../images/lucro_por_mes.png")
plt.show()

#%%
# margem de lucro
#nesse caso vendas = faturamento_individual
df_tratado_com_vendas = df[df["Vendas"]>0].copy()
df_tratado_com_vendas["margem_de_lucro_em_%"] = df_tratado_com_vendas["Lucro"]/df_tratado_com_vendas["Vendas"] * 100

#%%
# desconto por categoria
df.groupby("Categoria").agg({"Desconto":"mean"})

# %%
#pedidos com prejuízo
filtro = df["Lucro"] < 0

pedidos_com_prejuízo = df[filtro].sort_values(by="Lucro").head(10)
pedidos_com_prejuízo



# %%
# =========================
# CONCLUSÕES
# =========================

# Faturamento Total: 2.297.200,86

# Lucro Total: 286.397,02

# Quantidade total de itens vendidos: 37.873

# Número total de vendas: 5.009

# Ticket médio por venda: 458,61

# O produto com maior faturamento foi o Canon imageCLASS 2200.

# A categoria com maior faturamento foi Tecnologia.

# A subcategoria mais lucrativa foi Copiers.

# A cliente com maior volume de compras foi Emily Phan.

# A região com maior faturamento foi West.

# O estado com maior lucro foi California.

# O produto com maior prejuízo foi o item TEC-MA-10000418.

# Descontos acima de 20% tendem a impactar negativamente o lucro.

# Novembro foi o mês com maior lucro no período analisado.


