#Violinplot é últil para visualizar a distribuição de uma variável numérica em diferentes categorias
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

#Criando dataframe
categorias = ['Eletronicos', 'Roupas', 'Alimentos', 'Livros']
vendas = {
    'Categorias': np.random.choice(categorias, 1000),
    'Vendas': np.random.normal(loc=50, scale=20, size=1000)
}

df = pd.DataFrame(vendas)

#Criando ViolinPlot com seaborn
plt.figure(figsize=(8, 6))
sns.violinplot(
    x='Categorias',
    y='Vendas',
    data=df,
    palette='muted'
)
plt.title('Distribuição de Vendas por Categoria')
plt.xlabel('Categoria')
plt.show()