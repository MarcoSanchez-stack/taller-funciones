# --- 1. DEFINICIÓN DE LA AGENDA ---
agenda = {} # Un diccionario vacío para guardar contactos (nombre: teléfono)

def gestionar_agenda():
    print("--- BIENVENIDO A TU AGENDA ---")
    
    while True:
        print("\nOpciones: 1. Agregar | 2. Buscar | 3. Eliminar | 4. Ver Agenda | 5. Salir")
        opcion = input("Elige un número: ")

        if opcion == "1":
            #el strip es para limpiar espacios en blanco y el capitalize para transformar la primera en  mayuscula el nombre que ingreo el ususario
            nombre = input("Nombre del contacto: ").strip().capitalize() 
            telefono = input(f"Teléfono de {nombre}: ")
            agenda[nombre] = telefono
            print(f"¡{nombre} guardado!")

        elif opcion == "2": 
            nombre = input("¿A quién buscas?: ").strip().capitalize()
            # .get() busca el nombre; si no existe, devuelve el mensaje de error
            resultado = agenda.get(nombre, "Contacto no encontrado.")
            print(f"Resultado: {resultado}")

        elif opcion == "3":
            nombre = input("Nombre a borrar: ").strip().capitalize()
            if nombre in agenda:
                del agenda[nombre] #del, delete, eliminar
                print(f"{nombre} ha sido eliminado.")
            else:
                print("Ese nombre no esta en la agenda.")

        elif opcion =="4":
            print("viendo agenda")
            for item in agenda:
                print(item)


        elif opcion == "5":
            print("Saliendo de la agenda... ¡Adiós!")
            break 
        else:
            print("Opción no válida, elige 1, 2, 3 , 4 o 5.")
            

            


gestionar_agenda()