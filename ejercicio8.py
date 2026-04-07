def simular_carrito():
    precios = []
    while True:
        prod = input("Nombre del producto (o 'pagar'): ")
        if prod.lower() == 'pagar': break
        
        precio = float(input(f"Precio de {prod}: "))
        precios.append(precio)
    
    total_sin_descuento = sum(precios)
    descuento = float(input("¿Qué % de descuento quieres aplicar? (0-100): "))
    
    # Fórmula: Total - (Total * (Porcentaje / 100))
    total_final = total_sin_descuento - (total_sin_descuento * (descuento / 100))
    
    print(f"Total a pagar: ${total_final:.2f}")

simular_carrito()