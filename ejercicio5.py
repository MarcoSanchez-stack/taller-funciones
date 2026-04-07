def contar_frecuencia():
    frase = input("Escribe una frase larga: ")
    # .lower() pasa todo a minúsculas para que 'Hola' y 'hola' sean lo mismo
    # .split() rompe la frase en una lista de palabras usando los espacios
    palabras = frase.lower().split()
    
    conteo = {} # Diccionario para guardar {palabra: cantidad}
    
    for p in palabras:
        # .get(p, 0) busca la palabra; si no existe, empieza en 0 y le suma 1
        conteo[p] = conteo.get(p, 0) + 1
    
    print("Resultado del conteo:", conteo)

# Activamos la función
contar_frecuencia()