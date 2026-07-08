def elegir_opcion():
    while True:
        try:
  

            opcion = int(input("Ingrese opcion: "))
            if opcion >=1 and opcion <=6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")

def cupos_genero(genero,diccionario_peliculas,diccionario_cartelera):
    genero = genero.strip().lower()
    acumulador_cupos = 0
    for codigo_peliculas, lista_atributos in diccionario_peliculas.items():
        if genero == lista_atributos[1]:
            for codigo_cartelera, lista_atributos_cartelera in diccionario_cartelera.items():
                if codigo_peliculas == codigo_cartelera:
                    acumulador_cupos += lista_atributos_cartelera[1]
    
    print(f"Hay {acumulador_cupos} cupos del genero {genero}")

def busqueda_precio(p_min,p_max,diccionario_cartelera,diccionario_peliculas):
    lista_peliculas_por_precio = []
    for codigo_cartelera, lista_atributos in diccionario_cartelera.items():
        if lista_atributos[0] >= p_min and lista_atributos[0] <= p_max and lista_atributos[1] > 0:
            for codigo_peliculas, lista_atributos_peliculas in diccionario_peliculas.items():
                if codigo_cartelera == codigo_peliculas:
                    lista_peliculas_por_precio.append(f"{lista_atributos_peliculas[0]}--{codigo_peliculas}")
        
    
    lista_peliculas_por_precio.sort()
    print(f"{lista_peliculas_por_precio}")



def actualizar_precio(codigo, nuevo_precio, diccionario_cartelera):
    for codigo in diccionario_cartelera:
        if codigo in diccionario_cartelera:
            return True
        else:
            return False





peliculas = {
'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español',False],
'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles',False],
}

cartelera = {
'P101': [5990, 40],
'P102': [7990, 0],
'P103': [4990, 25],
'P104': [6990, 12],
'P105': [8990, 8],
'P106': [7490, 3],
}

while True:
    
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================")


    opcion = elegir_opcion()

    if opcion == 1:
        genero_buscado  = input("Ingrese el genero a buscar: ")
        cupos_genero(genero_buscado,peliculas,cartelera)

    elif opcion == 2:
        while True:
            try:
                precio_minimo = int(input("Ingrese el precio minimo: "))
                precio_maximo = int(input("Ingrese el precio maximo: "))
                if (precio_minimo and precio_maximo >= 0) and (precio_minimo <= precio_maximo):
                    busqueda_precio(precio_minimo,precio_maximo,cartelera,peliculas)
                    break
            except ValueError:
                print("Debe ingresar valores enteros")

    
    elif opcion == 6:
        print("Programa finalizado.")
        break


    