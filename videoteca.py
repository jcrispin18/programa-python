catalogo = [
    ["Oppenheimer", 2023, 8.3, "Drama"],
    ["Dune", 2021, 8.0, "Ciencia ficcion"],
    ["Joker", 2019, 8.4, "Drama"],
    ["Spiderman", 2002, 8.1, "Accion"],
    ["Barbie", 2023, 6.9, "Comedia"],
    ["Interstellar", 2014, 8.7, "Ciencia ficcion"],
    ["The Batman", 2022, 7.8, "Accion"],
]
def contar_titulos(matriz, umbral, anio_limite):
    contador = 0
    for fila in matriz:
        anio = fila[1]
        nota = fila[2]
        if nota >= umbral and anio > anio_limite:
            contador += 1
    return contador
total = contar_titulos(catalogo, 8.0, 2020)
print("Titulos que cumplen ambos criterios:", total)
    