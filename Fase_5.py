# Nombre del estudiante: Loren Paola Rodriguez
# Grupo: 213022B_2204
# Programa: Ingeniería en IA y CD
# Código fuente: Autoría propia

matriz_catalogo = [
    ["Sakura Card Captors: La película", 1999, 8.0, "Fantasía"],
    ["Sakura Card Captors 2: La carta sellada", 2000, 8.5, "Fantasía"],
    ["El viaje de Chihiro", 2001, 9.0, "Fantasía"],
    ["El castillo ambulante", 2004, 8.8, "Fantasía"],
    ["Mi vecino Totoro", 1988, 8.5, "Fantasía"],
    ["Dragon Ball Z: La batalla de los dioses", 2013, 8.2, "Acción"],
    ["Dragon Ball Super: Broly", 2018, 8.9, "Acción"],
    ["Your Name", 2016, 9.0, "Romance"],
    ["Suzume", 2022, 8.3, "Fantasía"],
    ["El chico y la garza", 2023, 8.1, "Fantasía"]
]

# Parámetros de selección
umbral = float(input("Ingrese la calificación mínima: "))
anio_limite = int(input("Ingrese el año mínimo de lanzamiento: "))
print("ANÁLISIS DE POPULARIDAD Y ACTUALIDAD DE LA VIDEOTECA")
print("Calificación mínima:", umbral)
print("Año mínimo de lanzamiento:", anio_limite)
print("------------------------------------------")

# Función para contar y mostrar los títulos que cumplen los criterios
def contar_titulos(matriz, umbral, anio_limite):
    contador = 0

    print("\nTÍTULOS QUE CUMPLEN LOS CRITERIOS")
    print("-" * 95)

    print(f"{'TÍTULO':<42} {'AÑO':>6} {'CALIFICACIÓN':>14} {'GÉNERO':<20}")
    print("-" * 95)

    for pelicula in matriz:
        if pelicula[2] >= umbral and pelicula[1] >= anio_limite:

            print(f"{pelicula[0]:<42} {pelicula[1]:>6} {pelicula[2]:>14.1f} {pelicula[3]:<20}")

            contador += 1

    print("-" * 95)

    return contador

# Llamar la función y mostrar el resultado
total = contar_titulos(matriz_catalogo, umbral, anio_limite)
print("Total de títulos que cumplen los criterios:", total)