#NOMBRE: Alexa Yanel Padilla Abregú
#DIVISION: 115-2
#RECUPERATORIO PRIMER PARCIAL

from Funciones import *
from Inputs import *
import os

cantidad_jurados = 3
cantidad_participantes = 6
lista_nombres_participantes = crear_array(6, "")
matriz_votos = crear_matriz(6, 3, 0)
bandera_nombres = False
notas_cargadas = False


while True:
    mostrar_menu()
    opcion_elegida = int(input("Su numero de opción (1-10): "))
    while opcion_elegida < 1 or opcion_elegida > 10:
        print("ERROR: Debe elegir una opción valida (numero del 1 al 10)")
        opcion_elegida = int(input("Su numero de opción (1-10): "))
    if opcion_elegida == 1:
            if cargar_nombres(cantidad_participantes, lista_nombres_participantes):
                print("Datos bien cargados")
                print(lista_nombres_participantes)
                bandera_nombres = True
            else:
                print("ERROR: No se pudieron cargar los nombres y apellidos.")
    elif opcion_elegida == 2:
        if bandera_nombres == False:
            print("ERROR: no hay nombres cargados")
        else:
            if cargar_votos(matriz_votos, lista_nombres_participantes) == True:
                print("Notas bien cargadas")
                notas_cargadas = True
            else:
                print("ERROR: Notas no se cargaron")
    elif opcion_elegida == 3:
        if bandera_nombres == False:
            print("ERROR: no hay nombres cargados")
        elif notas_cargadas == False:
            print("ERROR: falta ingreso de puntaje")
        else:
            for i in range(cantidad_participantes):
                print("\n-------------------------------")
                mostrar_calificacion(lista_nombres_participantes, matriz_votos, i)
                print("-------------------------------")

    elif opcion_elegida == 4:
        if bandera_nombres == False:
            print("ERROR: no hay nombres cargados")
        elif notas_cargadas == False:
            print("ERROR: falta ingreso de puntaje")
        else:
            print("\n--- Participantes con promedio mayor a 4 ---")
            filtrar_promedios(lista_nombres_participantes, matriz_votos, 4)

    elif opcion_elegida == 5:
        if bandera_nombres == False:
            print("ERROR: no hay nombres cargados")
        elif notas_cargadas == False:
            print("ERROR: falta ingreso de puntaje")
        else:
            print("\n--- Participantes con promedio mayor a 8 ---")
            filtrar_promedios(lista_nombres_participantes, matriz_votos, 8)

    elif opcion_elegida == 6:
        if bandera_nombres == False:
            print("ERROR: no hay nombres cargados")
        elif notas_cargadas == False:
            print("ERROR: falta ingreso de puntaje")
        else:
            mostrar_jurado_estricto(matriz_votos)
    
    elif opcion_elegida == 7:
        if bandera_nombres == False:
            print("ERROR: no se ingresaron nombres")
        elif notas_cargadas == False:
            print("ERROR: falta cargar votos")
        else:
            mostrar_ganador(lista_nombres_participantes, matriz_votos)

    elif opcion_elegida == 8:
        if bandera_nombres == False:
            print("ERROR: no se ingresaron nombres")
        elif notas_cargadas == False:
            print("ERROR: falta cargar votos")
        else:
            busqueda = input("Ingrese apellido o parte del apellido a buscar: ")
            buscar_por_apellido(lista_nombres_participantes, matriz_votos, busqueda)
    elif opcion_elegida == 9:
        print("\n--- ORDENAMIENTO BURBUJEO (MAYOR A MENOR) ---")
        numeros = [2, 4, 145, 29, 8, 57]
        print("Array original:")
        print(numeros)
        burbujeo_mayor_a_menor(numeros)
        print("Array ordenado de MAYOR a MENOR:")
        print(numeros)

    elif opcion_elegida == 10:
        print("Saliste del programa.")
        break


