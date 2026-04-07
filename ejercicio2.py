
#tupla nomreb y nota, que arroje los estudiantes con notas mayores o iguales a 3.0
def obtener_aprobados(lista_estudiantes):
    aprobados = [] #la variable es [para ingresar los estudiantes con notas mayores a 3]
    # Recorremos cada pareja (nombre, nota)
    for nombre, nota in lista_estudiantes: #for es un ciclo finito, el while es un ciclo que se le da una condicion para romperse
        if nota >= 3.0:
            aprobados.append(nombre) #append papra agregar un elemento en la lista de aprobados
    return aprobados #devuelve los estudiantes con notas mayor o igual a 3.0

#la variable es para los datos de los estudiantes ingresados, contiene las tuplas de nombre y nota
estudiantes_registro = [] 
while True:
    nom = input("Nombre del estudiante (o 'fin'): ")
    if nom.lower() == 'fin': break

    #la variable n es para capturar desde el usuario la nota, aqui usamos el nombre que capturamos previamente
    n = float(input(f"Nota de {nom}: ")) 
    # Creamos una TUPLA (datos agrupados entre paréntesis)
    estudiantes_registro.append((nom, n)) 

resultado = obtener_aprobados(estudiantes_registro)
print("Los que aprobaron son:", resultado)