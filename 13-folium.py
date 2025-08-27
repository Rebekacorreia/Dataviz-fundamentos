import folium

#criando um mapa centrado em uma localização específica latitude/longitude
mapa = folium.Map(location=[-23.5505, -46.6333], zoom_stard=12)

#Adicionando marcações no mapa
cafeterias = [
    {"localizacao":[-23.5673, -46.6483], "nome": "Cafetetia A"},
    {"localizacao":[-23.5685, -46.6621], "nome": "Cafetetia B"},
    {"localizacao":[-23.5489, -46.6366], "nome": "Cafetetia C"},
    {"localizacao":[-23.5550, -46.6250], "nome": "Cafetetia D"}
]

for cafe in cafeterias:
    folium.Marker(
        location=cafe['localizacao'],
        popup=cafe['nome'],
        icon=folium.Icon(color='blue', icon='coffee')
    ).add_to(mapa)

    mapa.save('data/mapa.html')