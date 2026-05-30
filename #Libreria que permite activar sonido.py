#Libreria que permite activar sonido
import time
print("===Simulador de microtonos===")
maximo_microtonos = 25

ingresar a Github: Crear new
Create a new
Create a new repository repositorio + add license
MitLicense y adjuntamos archivos

#Paso 1
print("=== Registro de equipaje ===")
#1.- Validar la cantidad total de equipaje a registrar
total_equipaje = 0
while total_equipaje <= 0:
    try:
        entrada = input("¿Cuántos equipajes desea registrar?: ")
        total_equipaje = int(entrada)
        if total_equipaje <= 0:
            print("Cantidad inválida, ingrese un entero positivo para continuar")
    except ValueError:
        print("Cantidad invalida, ingrese un entero positivo para continuar")
    #inicialización de contadores
    equipaje_cabina = 0
    equipaje_bodega =0
#2 Ciclo de registro del equipaje
    for i in range(total_equipaje):
        print(f"Registro del equipaje {i+1} ---")
        codigo_ticket = ""
        while True:
            codigo_ticket = input("Ingrese codigo de ticket (ej: TK100)")
            #validar el largo del código
            if len(codigo_ticket) < 5:
                print("Error, el código debe tener al menos 5 caracteres")
                continue
            #validar que no tenga espacios
            tiene_espacios = False
            for caracter in codigo_ticket:
                if caracter == " ":
                    tiene_espacios = True
            if tiene_espacios:
                print("Error el código no debe incluir espacios")
                continue
            break
            #validación del peso
        peso = -1
        while peso <= 0:
            try:
                entrada_peso = input("ingrese el peso del equipaje en KG")
                peso = int(entrada_peso)
                if peso <= 0:
                    print("Error de pesaje, ingrese un número positivo para el peso")
            except ValueError:
                print("Error de pesaje, ingrese un número positivo para el peso")
        #Clasificación de equipaje 
            if peso > 10:
                equipaje_bodega += 1
                print("Clasificado como equipaje de bodega")
            else:
                equipaje_cabina += 1
                print("Clasificado como equipaje de cabina")
    print("=============================================")
    print(f"El avión transportará {equipaje_cabina} equipajes en Cabina y {equipaje_bodega} en Bodega")
    print("=============================================")
de python y agregar siguiente estructura escrita:
Abrir Visual Estudio ConnectionAbortedError
Crear carpeta con idea o nombre proyecto
para crear o comenzar a trabajar en 
un New File formato Python (Formato deseado)(formato escogido por el usuario)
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
#Paso 2
%java JuckeBox4

Before sorting
[Pink Moon:Nick Drake,Somersaut:Zero 7,Shiva
 Moon: Prem Joshua, Circles: BT, Deep Channel:
 Afro Cellts, Passenger:
 Headmix,listen:tahiti 80,listen:tahiti 80, listen:
 tahiti 80, listen: tahiti
 80, circles: BT]

#Paso 2
After sorting UserWarningthe Song´s own
compareTol)
(sort by Title)
[Circles: BT, Circles: BT, Deep Channel: Afro Celts,
 listen:
 taihity
 taihiti 80, Listen: tahiti 80, listen: tahiti 80,
 passenger:
 headmix, Pink Moon: Nick Drake, Shiva Moon:
 Prem joshua, Somer sault: Zero 0]

After sorting UserWarningthe ArtistCompare
Comparator (sort by artist name)
[Deep Channel: Afro Celts, Circles: BT, Circules:
 BT, Passenger:
 headmix, Pink Moon: Nick Drake, Shiva Moon:
  Prem Joshua, listen:
  tahiti 80, listen: tahiti 80 zero 7]listen: tahiti 80, somersaut:
]]
]