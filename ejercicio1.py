def mostrar_menu():

    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Registrar mascota")
    print("2. Consultar mascota")
    print("3. Dar de baja mascota")
    print("4. Actualizar estado")
    print("5. Listar mascotas")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    opcion = 0
    while opcion < 1 or opcion > 6:
        try:
            opcion = int(input("Ingrese una opción (1-6): "))
            if opcion < 1 or opcion > 6:
                print("Error: Debe ingresar un número entre 1 y 6.")

        except ValueError:
            print("Error: Debe ingresar un número entero válido.")
        
    return opcion

def validar_apodo(apodo):

    return len(apodo.strip()) > 0

def validar_meses(meses):

    return isinstance(meses, int) and meses > 2

def validar_temperatura(temperatura):

    return isinstance(temperatura, float) and temperatura > 30

def agregar_mascota(mascotas):

    apodo = input("Ingrese el apodo de la mascota: ")

    if not validar_apodo(apodo):
        print("Error: El apodo no puede estar vacío ni ser solo espacios en blanco.")
        return

    try:
        meses = int(input("Ingrese los meses de la mascota (en años): "))

    except ValueError:
        print("Error: El mes debe ser un número entero.")

        return

    if not validar_meses(meses):

        print("Error: El mes debe ser un número entero mayor que dos.")

        return
    try:

        temperatura = float(input("Ingrese la tenperatura de su mascota (en C°): "))

    except ValueError:
        print("Error: La temperatura debe ser un número decimal.")

        return

    if not validar_temperatura(temperatura):
        print("Error: La temperatura debe ser un número decimal mayor que .")

        return

    mascota = {
        "apodo": apodo,
        "meses": meses,
        "temperatura": temperatura,
        "vacunado": False
    }
    
    mascotas.append(mascota)
    print(f"Mascota '{apodo}' agregada exitosamente.")

def buscar_mascota(mascotas, apodo):
    for i in range(len(mascotas)):
        if mascotas[i]["apodo"] == apodo:
            return i
    return -1

def actualizar_estado(mascotas):
    for mascota in mascotas:
        if mascota["temperatura"] <= 38.5:
            mascota["adoptado"] = True
        else:
            mascota["adoptado"] = False

def mostrar_mascotas(mascotas):
    actualizar_estado(mascotas)
    print("\n=== LISTA DE MASCOTAS ===")
    if len(mascotas) == 0:
        print("No hay mascotas registradas.")
        return
    
    for mascota in mascotas:
        estado = "VACUNADO" if mascota["vacunado"] else "PENDIENTE VACUNA"
        print(f"Apodo: {mascota['apodo']}")
        print(f"Meses: {mascota['meses']}")
        print(f"Temperatura: {mascota['temperatura']}")
        print(f"Estado: {estado}")
        print("********************************************")

def main():
    mascotas = []
    opcion = 0
    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()
        
        match opcion:
            case 1:
                agregar_mascota(mascotas)

            case 2:
                apodo_buscar = input("Ingrese el apodo exacto de la mascota a buscar: ")
                pos = buscar_mascota(mascotas, apodo_buscar)
                if pos != -1:
                    m = mascotas[pos]
                    estado = "ADOPTADO" if m["adoptado"] else "EN ADOPCION"
                    print(f"\nMascota encontrada en la posición {pos}:")
                    print(f"Apodo: {m['apodo']} | Meses: {m['meses']} | Temperatura: {m['Temperatura']} | Estado: {estado}")

                else:
                    print(f"No se encontró ninguna mascota con el nombre '{apodo_buscar}'.")

            case 3:
                apodo_eliminar = input("Ingrese el nombre exacto de la mascota a eliminar: ")
                pos = buscar_mascota(mascotas, apodo_eliminar)
                if pos != -1:
                    mascotas.pop(pos)
                    print(f"La mascota '{apodo_eliminar}' fue eliminada correctamente.")

                else:
                    print(f"La mascota '{apodo_eliminar}' no se encuentra registrada.")

            case 4:
                actualizar_estado(mascotas)
                print("El estado de todas las mascotas ha sido actualizado.")
           
            case 5:
                mostrar_mascotas(mascotas)

            case 6:
                print("Gracias por utilizar el sistema veterinario. ¡Hasta pronto!")

if __name__ == "__main__":

    main()