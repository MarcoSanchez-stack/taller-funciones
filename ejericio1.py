def analizar_notas(lista_notas):
    # Hacemos los cálculos
    promedio = sum(lista_notas) / len(lista_notas)
    suma= sum(lista_notas)
    longitud = len(lista_notas)
    nota_alta = max(lista_notas)
    nota_baja = min(lista_notas)
    return promedio, nota_alta, nota_baja, suma, longitud #devuelve una tupla de 5 elementos

# --- AQUÍ EMPIEZA LA PARTE PARA INGRESAR DATOS ---3


notas_usuario = [] # Creamos una lista vacía para ir guardando lo que escribas

print("Escribe las notas una por una. Cuando termines, escribe 'fin'.")

while True:
    entrada = input("Ingresa una nota (o 'fin' para terminar): ")
    
    if entrada.lower() == "fin":
        break # Esto rompe el ciclo y deja de pedir notas
    
    # Convertimos el texto ingresado a un número decimal (float)
    nota_numerica = float(entrada)
    notas_usuario.append(nota_numerica)

# Al final, si la lista no está vacía, llamamos a la función
if len(notas_usuario) > 0:
    p, alta, baja, suma, longitud = analizar_notas(notas_usuario)
    print("--- RESULTADOS ---")
    print(f"Promedio: {p}")
    print(f"Nota más alta: {alta}")
    print(f"Nota más baja: {baja}")
    print(f"la suma de las notas: {suma}")
    print(f"total de las notas son: {longitud}")
else:
    print("No ingresaste ninguna nota.")


 


    