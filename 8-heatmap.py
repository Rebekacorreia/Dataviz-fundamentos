import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
#must install pandas, matplotlib, numpy

#Criando dados de preço de ações para diferentes empresas ao longo do trimestre
empresas=['Empresa A', 'Empresa B', 'Empresa C', 'Empresa D']
trimentes=['T1','T2','T3','T4']


#valores aleatório entre 0 a 100 para simular os preços das ações 4 linhas e 4 colunas
dados = np.random.rand(4, 4) * 100

#criando dataframe com dados
df = pd.DataFrame(
    dados,
    columns=trimentes,
    index=empresas
)

#Criando o heatmap usando seaborn
plt.figure(figsize=(8, 6))
sns.heatmap(df, annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Preços de ações por trimeste')
plt.xlabel('Trimestre')
plt.ylabel('Empresa')
plt.show()


