import matplotlib.pyplot as plt
import numpy as np

#Criando dados random
pontuacoes = np.random.randint(50, 100, 100)

#Criando o histograma
plt.figure(figsize=(8, 5))
plt.hist(
    pontuacoes,
    bins=10,
    color='skyblue',
    edgecolor='black'
)

#Adicionando legenda ao gráfico
plt.xlabel('Pontuação')
plt.ylabel('Frequência')
plt.title('Distribuição das pontuações do teste')

plt.show()

