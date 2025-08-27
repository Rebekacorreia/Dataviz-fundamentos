import matplotlib.pyplot as plt
#pip install numpy 
import numpy as np
from mpl_toolkits.mplot3d import Axes3D

#Gerando dados aleatórios
x = np.random.rand(50)
y = np.random.rand(50)
z = np.random.rand(50)

print(x)
print(y)

#Criando gráfico de dispersão
plt.figure(figsize=(8, 6))
plt.scatter(x, y)
plt.title('Dispersão com gráficos aleatórios')
plt.xlabel('Eixo X')
plt.ylabel('Eixo Y')
plt.grid(True)
plt.show()

#Criando gráfico tridimensional 
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')

ax.scatter(x, y, z)

#Definindo rótulos
ax.set_xlabel('Eixo X')
ax.set_ylabel('Eixo X')
ax.set_zlabel('Eixo X')
ax.set_title('Dispersão com gráficos aleatórios tridimensional')

plt.show()
