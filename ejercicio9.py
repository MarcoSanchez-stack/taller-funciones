def agrupar_productos():
    categorias = {}
    
    while True:
        prod = input("Producto (o 'fin'): ")
        if prod.lower() == 'fin': break
        cat = input(f"¿A qué categoría pertenece {prod}?: ").capitalize()
        
        # Si la categoría no existe en el diccionario, creamos una lista vacía
        if cat not in categorias:
            categorias[cat] = []
        
        # Metemos el producto en la lista de esa categoría
        categorias[cat].append(prod)
    
    print("\nInventario organizado:")
    for cat, lista in categorias.items():
        print(f"- {cat}: {lista}")

agrupar_productos()