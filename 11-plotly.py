#Criando o primeiro gráfico interativo usando plotly
import plotly.graph_objs as go
import plotly.express as px
import pandas as pd

#Criando dataframe
data = {
    'Date': pd.date_range(start='2024-01-01', periods=100),
    'StockA': [100 + i for i in range(100)],
    'StockB': [120 - i for i in range(100)],
    'StockC': [90 + (i * 0.5) for i in range(100)]
}

df = pd.DataFrame(data)
#print(df)

#Criando o gráfico de linhas interativo com plotly
fig = go.Figure()
#Adicionar informações camada a camada
#Stock A
fig.add_trace(go.Scatter(
    x=df['Date'],
    y=df['StockA'],
    mode='lines',
    name='Stock A'
))
#Stock B
fig.add_trace(go.Scatter(
    x=df['Date'],
    y=df['StockB'],
    mode='lines',
    name='Stock B'
))
#Stock C
fig.add_trace(go.Scatter(
    x=df['Date'],
    y=df['StockC'],
    mode='lines',
    name='Stock C'
))

#Layout do gráfico
fig.update_layout(
    title='Variação de preço ao longo do tempo',
    xaxis_title='Data',
    yaxis_title='Preço',
    hovermode='x'   
)

fig.show(renderer="browser")