import matplotlib.pyplot as plt

#Dados
meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun']
vendas = [150, 200, 180, 300, 250, 400]

#Crindo gráfico de linha
plt.figure(figsize=(8, 5))
plt.plot(
    meses, #eixo X
    vendas, #eixo Y
    marker='o', #Style
    linestyle='-',
    color='blue',
    label='vendas'
)

#Adicionando título ao gráfico
plt.xlabel('Mês')
plt.ylabel('Vendas')
plt.title('Vendas ao longo dos Meses')
plt.legend()
plt.grid(True)

#Exibindo gráfico
plt.show()
