import seaborn as sns
import plotly.express as px

'''Lista de datasets disponíveis
['anagrams', 'anscombe', 'attention', 'brain_networks', 'car_crashes', 'diamonds', 'dots', 'dowjones', 'exercise', 'flights', 'fmri', 'geyser', 'glue', 'healthexp', 'iris', 'mpg', 'penguins', 'planets', 'seaice', 'taxis', 'tips', 'titanic']
#print(sns.get_dataset_names())'''

#Carregando dataset
data = sns.load_dataset('car_crashes')

#print(data)

#Criando um gráfico de dispersão interativo com plotly
fig = px.scatter(
    data,
    x='speeding', #velocidade
    y='alcohol', #nível de álcool no sangue
    size='total', #total de batidas
    color='abbrev', #Estados
    hover_data=['ins_premium', 'ins_losses'], #dados extras no hover
    title='Dispersão de batidas de carro: Velocidade VS Álcool'
)

#Mostrando o gráfico
fig.show(renderer='browser')
