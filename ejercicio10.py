def sistema_votacion():
    votos = {}
    invalidos = 0
    total_votos = 0

    print("--- SISTEMA DE VOTACIÓN INTERACTIVO ---")
    print("Escribe el nombre del candidato y pulsa Enter.")
    print("Para ver los resultados finales, escribe la palabra: fin")

    while True:
        # 1. LEER LA ENTRADA
        # .strip() es VITAL: quita espacios invisibles que dañan la comparación
        entrada = input("\n> Ingrese voto (o 'fin'): ").strip()

        # 2. LA CONDICIÓN DE SALIDA (Debe ir de PRIMERO)
        # Si no la pones de primero, el programa intenta contar 'fin' como un nombre
        if entrada.lower() == "fin":
            print("...Cerrando urnas y calculando...")
            break 

        # 3. CONTAR EL VOTO
        if entrada == "":
            print("Voto en blanco registrado.")
            invalidos += 1
        else:
            # .capitalize() hace que 'juan' y 'JUAN' sean el mismo 'Juan'
            candidato = entrada.capitalize()
            votos[candidato] = votos.get(candidato, 0) + 1
            print(f"Voto para {candidato} guardado.")
        
        # Sumamos al contador total para el porcentaje
        total_votos += 1

    # 4. MOSTRAR RESULTADOS (Fuera del while)
    print("\n" + "="*30)
    print("      RESULTADOS FINALES")
    print("="*30)

    if total_votos > 0:
        # Recorremos el diccionario para mostrar candidato y su %
        for nombre, cantidad in votos.items():
            porcentaje = (cantidad / total_votos) * 100
            print(f"Candidato: {nombre:10} | Votos: {cantidad} ({porcentaje:.1f}%)")
        
        # Mostramos los inválidos
        porc_inv = (invalidos / total_votos) * 100
        print(f"Votos Inválidos: {invalidos:10} | ({porc_inv:.1f}%)")
        print(f"TOTAL DE VOTOS: {total_votos}")
    else:
        print("No se ingresó ningún voto.")

# ESTA LÍNEA ES EL "ENCENDIDO" (Debe estar pegada a la izquierda)
sistema_votacion()