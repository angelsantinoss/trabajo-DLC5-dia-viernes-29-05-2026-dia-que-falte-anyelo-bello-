import(winsdo) import windsound
         ↑
      no escribir
print("Bienvenido al sistema de gestión de Eco-Bicis Urbanas")
capacidad_maxima = 25
bicis_disponibles = 25
viajes_activos = 0
ejecutando = True
while ejecutando:
    print("=== MENÚ PRINCIPAL ===")
    print("1. Bicicletas disponibles")
    print("2. Arrendar bicicletas (Salida)")
    print("3. Devolver bicicletas (Entrada)")
    print("4. Historial de viajes activos")
    print("5. Salir")    
    try:
        opcion = int(input("Seleccione una opción (1-5): "))
    except ValueError:
        print("Opción Inválida. Por favor ingrese una opción entre 1 a 5")
        continue
    #Opción 1 - Bicicletas Disponibles
    if opcion == 1:
        print(f"\n[INFO] Cantidad actual de bicicletas disponibles: {bicis_disponibles}")
    #Opción 2 - Arrendar bicicletas
    elif opcion == 2:    
        print(f"\n bicicletas disponibles: {bicis_disponibles}")
        if bicis_disponibles == 0:
            print("Lo sentimos, no quedan bicicletas disponibles en este momento")
        else:
            try:
                cantidad_a_arrendar = int(input("¿Cuántas bicicletas desea arrendar?: "))
                if cantidad_a_arrendar <= 0:
                    print("error, la cantidad a arrendar debe ser mayor a 0")
                elif cantidad_a_arrendar > bicis_disponibles:
                    print(f"No hay suficientes bicicletas. Solo puede arrendar hasta {bicis_disponibles}")
                else:
                    bicis_disponibles -= cantidad_a_arrendar
                    viajes_activos += cantidad_a_arrendar
                    print(f"Arriendo exitoso, ha retirado {cantidad_a_arrendar} bicicletas")
            except ValueError:
                print("error, debe ingresar un número entero válido")
    #Opcion 3 - Devolver Bicicletas
    elif opcion == 3:
        print(f"\n-- Devolución de bicicletas:(Espacio libre {capacidad_maxima - bicis_disponibles})")
        try:
            cantidad_a_devolver = int(input("¿Cuántas bicicletas desea devolver?: "))
            if cantidad_a_devolver <= 0:
                print("Error: la cantidad a devolver debe ser mayor a 0")
            elif bicis_disponibles + cantidad_a_devolver > capacidad_maxima:
                print(f"Error, no se pueden devolver tantas bicicletas. capacidad {capacidad_maxima}")
            else:
                bicis_disponibles += cantidad_a_devolver
                viajes_activos -= cantidad_a_devolver
                print(f"Devolución exitosa, ha regresado {cantidad_a_devolver} biciletas")
        except ValueError:
            print("Error, debe ingresar un número entero válido")
    #Opción 4 estatus 
    elif opcion == 4:
        print(f"\n[HISTORIAL] actualmente hay {viajes_activos} bicicleta(s) en uso por usuarios")
    #Opción 5 salir
    elif opcion == 5:
        print("Saliendo del sistema.....")
    else:
        print("Opción fuera de rango. Por favor, elija número del 1 al 5")
