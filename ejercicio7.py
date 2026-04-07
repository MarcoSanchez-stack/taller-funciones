def reporte_estudiante():
    nombre = input("Nombre del alumno: ")
    nota = float(input(f"Nota de {nombre}: "))
    
    # Usamos tuplas (mínimo, máximo, letra)
    escalas = [
        (4.5, 5.0, "A"),
        (3.5, 4.4, "B"),
        (3.0, 3.4, "C"),
        (0.0, 2.9, "F")
    ]
    
    letra_final = "Nota fuera de rango"
    for minimo, maximo, letra in escalas:
        if minimo <= nota <= maximo:
            letra_final = letra
            break # Si ya la encontró, deja de buscar
            
    print(f"ESTUDIANTE: {nombre} | CALIFICACIÓN: {letra_final}")

reporte_estudiante()