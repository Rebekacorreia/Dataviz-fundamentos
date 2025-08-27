import matplotlib.pyplot as plt

#Dados
vendedores = ['João', 'Maria', 'Pedro', 'Ana']
qtd_vendas = [45, 60, 30, 55]

#Criando gáfico de barras
plt.figure(figsize=(8, 5))
plt.bar(
    vendedores,
    qtd_vendas,
    color='green'
)

#adicionando título
plt.xlabel('Vendedores')
plt.ylabel('Quantidade vendida')
plt.title('Quantidade de Produtos Vendidos por Vendedores')

plt.show()