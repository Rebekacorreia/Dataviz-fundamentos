import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#Criando dados
data = {
    'Preco':[20, 25, 30, 18, 22],
    'Quantidade':[100, 120, 90, 110, 105],
    'Receita':[2000, 3000, 2700, 1980, 2310]
}

df = pd.DataFrame(data)
print(df)

#Criando um pairplot com o seabor
sns.set(style='ticks')
sns.pairplot(df, diag_kind='kde')
plt.suptitle('Relações entre preço, quantidade e receira', y=1.02)
plt.show()

