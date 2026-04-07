def calcular_total_inventario():
    inventario = []
    while True:
        nombre = input("Producto (o 'fin'): ")
        if nombre.lower() == 'fin': break
        
        # Guardamos precio (decimal) y cantidad (entero)
        precio = float(input(f"Precio de {nombre}: "))
        cantidad = int(input(f"¿Cuántos hay de {nombre}?: "))
        
        # Guardamos todo como un "pequeño diccionario" dentro de la lista
        inventario.append({"nombre": nombre, "precio": precio, "cantidad": cantidad})

    total = 0
    for prod in inventario:
        # Multiplicamos y sumamos al acumulador 'total'
        total += prod["precio"] * prod["cantidad"]
    
    print(f"El valor total de tu inventario es: {total}")


calcular_total_inventario()