import matplotlib.pyplot  as plt
import pandas as pd

df = pd.read_csv('data/Pedidos.csv')

#Gráfico 1 - Apresentar a quantidade de unidades vendida por região
plt.figure(figsize=(8, 6))
df.groupby('Regiao')['Unidades'].sum().plot(kind='bar', color='skyblue')
plt.title('Unidades vendidas por região')
plt.xlabel('Regiao')
plt.ylabel('Total de unidades vendidas')
plt.xticks(rotation=45)
plt.show()

#Gráfico 2 - Distribuição das vendas por item(pizza)
plt.figure(figsize=(8, 5))
df['Item'].value_counts().plot(kind='pie', autopct='%.1f%%', startangle=90)
plt.title('Distribuição das vendas por item')
plt.axis('equal')
plt.show()

#Gráfico 3 - Relação entre preço unitário e quant de unidades vendidas (dispersão)
plt.figure(figsize=(8, 6))
plt.scatter(
    df['PrecoUnidade'],
    df['Unidades'],
    color='orange'
)

plt.title('Relação entre preço unitário e quantidade de unidades')
plt.xlabel('Preço unitário')
plt.grid(True)
plt.show()

#Gráfico 4 - Quantidade de unidades vendidas ao longo do tempo (gráfico de linha)

#convertendo a coluna datapedido para o formato de data
df['DataPedido'] = pd.to_datetime(df['DataPedido'])

plt.figure(figsize=(10, 6))
df.groupby('DataPedido')['Unidades'].sum().plot(kind='line', marker='o', color='green')
plt.title('Quantidade de Unidades vendidas ao longo do tempo')
plt.xlabel('Data do pedido')
plt.ylabel('Total de Unidades vendidas')
plt.grid(True)
plt.show()

#Gráfico 5 - Unidades vendidas por estado em cada região(gráfico de barras empilhadas)
pivot = df.pivot_table(
    index='Estado',
    columns='Regiao',
    values='Unidades',
    aggfunc='sum',
    fill_value=0
)
plt.figure(figsize=(10,6))
pivot.plot(kind='bar', stacked=True)
plt.title('Quantidade de unidades vendidas por estado de cada região')
plt.xlabel('Estado')
plt.ylabel('Total de unidades venddas')
plt.legend(title='Regiao', loc='upper left', bbox_to_anchor=(1.05, 1))
plt.xticks(rotation=45)
plt.show()