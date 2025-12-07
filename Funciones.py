
from Inputs import *


def mostrar_menu():
    """
    Muestra el menu del programa 
    """
    print("\n--- MENU ---")
    print("1. Cargar nombre y apellido del participante")
    print("2. Cargar calificaciones")
    print("3. Mostrar calificaciones")
    print("4. Mostrar participantes con promedio mayor a 4")
    print("5. Mostrar participantes con promedio mayor a 8")
    print("6. Mostrar jurados más estrictos")
    print("7. Mostrar ganador/es")
    print("8. Buscar participante por apellido")
    print("9. Ordenamiento de mayor a menor (burbujeo)")
    print("10. Salir del programa")


def crear_array(cantidad_elementos: int, valor_inicial: any) -> list:
    """
    Crea un array con la cantidad de participantes
    """
    array = [valor_inicial] * cantidad_elementos
    return array

###########################

#MATRICES

def crear_matriz(cantidad_filas:int,cantidad_columnas:int,valor_inicial:any) -> list:
    matriz = []
    for i in range(cantidad_filas):
        fila = [valor_inicial] * cantidad_columnas
        matriz += [fila]
    return matriz

def mostrar_matriz(matriz: list) -> None:
    for fila in range(len(matriz)):
        for columna in range(len(matriz[fila])):
            print(f"{matriz[fila][columna]}", end=" ")
        print("") 



################################

#MOSTRAR CALIFICACIONES:


def sumar_puntaje(matriz:list, indice:int, modo:str) -> int:
    suma = 0
    
    if modo == "col":  
        # suma una fila completa (jurados de 1 participante)
        for col in range(len(matriz[indice])):
            if type(matriz[indice][col]) == int:
                suma += matriz[indice][col]

    elif modo == "fil":
        #suma una columna (todos los participantes 1 jurado)
        for fil in range(len(matriz)):
            if type(matriz[fil][indice]) == int:
                suma += matriz[fil][indice]

    return suma


def calcular_promedio(matriz:list, indice:int, total:int, modo:str) -> float:
    cantidad = 0

    if modo == "col":
        cantidad = len(matriz[indice])

    elif modo == "fil":
        cantidad = len(matriz)

    promedio = total / cantidad
    return promedio


def sumar_y_promediar(matriz:list, indice:int, modo:str) -> float:
    total = sumar_puntaje(matriz, indice, modo)
    promedio = calcular_promedio(matriz, indice, total, modo)
    return promedio


def mostrar_calificacion(lista_participantes:list, matriz_votos:list, indice:int) -> bool:
    retorno = False

    if type(matriz_votos) == list and len(matriz_votos) > 0:
        if type(matriz_votos[indice]) == list:

            # Mostrar nombre y apellido separado
            mostrar_nombre_apellido(lista_participantes[indice])

            for col in range(len(matriz_votos[indice])):
                print(f"Puntuacion jurado {col + 1}: {matriz_votos[indice][col]}")

            promedio = sumar_y_promediar(matriz_votos, indice, "col")
            print(f"Promedio: {promedio:.2f}")

            retorno = True

    return retorno

###############################

def filtrar_promedios(lista_participantes: list, matriz_votos: list, consigna: int) -> bool:
    """
    Muestra participantes cuyo promedio es mayor a una consigna dada (4 u 8).
    Reutiliza sumar_y_promediar() y mostrar_calificacion().
    """
    retorno = False
    cantidad = 0

    for i in range(len(lista_participantes)):
        promedio = sumar_y_promediar(matriz_votos, i, "col")

        if promedio > consigna:
            cantidad += 1
            mostrar_calificacion(lista_participantes, matriz_votos, i)
            print("-------------------------------")
            retorno = True

    if cantidad == 0:
        print(f"No hay participantes con promedio mayor a {consigna}")
        retorno = True

    return retorno


########################

def calcular_jurado_estricto(matriz: list) -> float:
    """
    Calcula el promedio mínimo entre los jurados.
    Un jurado estricto = el que tiene menor promedio.
    """
    bandera = False
    minimo = 0

    for col in range(len(matriz[0])):
        promedio = sumar_y_promediar(matriz, col, "fil")

        if bandera == False:
            minimo = promedio
            bandera = True
        else:
            if promedio < minimo:
                minimo = promedio

    return minimo

def mostrar_jurado_estricto(matriz_votos: list) -> bool:
    """
    Muestra qué jurado/s tienen el promedio más bajo.
    """
    if type(matriz_votos) != list or len(matriz_votos) == 0:
        return False

    valor_minimo = calcular_jurado_estricto(matriz_votos)

    print("\nEl/Los jurado/s más estricto/s:")

    # Recorrer cada jurado (por columna)
    for col in range(len(matriz_votos[0])):
        promedio_jurado = sumar_y_promediar(matriz_votos, col, "fil")

        if promedio_jurado == valor_minimo:
            print(f"  → Jurado {col + 1} con promedio {promedio_jurado:.2f}")

    return True

##############################

#MOSTRAR GANADOR

def mostrar_ganador(lista_participantes: list, matriz_votos: list) -> bool:
    """
    Muestra el/los participante/s con el promedio más alto.
    Si hay empate, lo indica.
    """
    if type(matriz_votos) != list or len(matriz_votos) == 0:
        return False

    print("\n--- GANADOR ---")

    nota_maxima = 0
    # Primero obtenemos la nota máxima
    for i in range(len(lista_participantes)):
        promedio = sumar_y_promediar(matriz_votos, i, "col")

        if i == 0:  # Primer participante → inicializar
            nota_maxima = promedio
        else:
            if promedio > nota_maxima:
                nota_maxima = promedio

    # Mostrar todos los participantes que tengan esa nota máxima
    cantidad_ganadores = 0
    for i in range(len(lista_participantes)):
        promedio = sumar_y_promediar(matriz_votos, i, "col")
        if promedio == nota_maxima:
            cantidad_ganadores += 1
            print(f" → {lista_participantes[i]} con promedio {promedio:.2f}")

    # Si hay más de un ganador, avisar
    if cantidad_ganadores > 1:
        print("\nHay un EMPATE. Aún no hay un ganador definitivo.")
    else:
        print("\n¡Ganador único encontrado!")

    return True

###############################

#APELLIDO BUSQUEDA CONSIGNA 7

def convertir_minusculas(cadena: str) -> str:
    """
        Convierte a minusculas las letras en mayusculas
    """
    resultado = ""
    for c in cadena:
        codigo = ord(c)
        if codigo >= 65 and codigo <= 90:  # A–Z
            resultado += chr(codigo + 32)  # convertir a minúscula
        else:
            resultado += c
    return resultado
    
def obtener_apellido(nombre_completo: str) -> str:
    indice = -1

    for i in range(len(nombre_completo)):
        if nombre_completo[i] == " ":
            indice = i
            break

    apellido = ""
    for i in range(indice + 1, len(nombre_completo)):
        apellido += nombre_completo[i]

    return apellido

def comparar_caracteres(cadena: str, busqueda: str) -> bool:
    # Ambas en minúsculas
    cadena = convertir_minusculas(cadena)
    busqueda = convertir_minusculas(busqueda)

    largo_cadena = len(cadena)
    largo_busqueda = len(busqueda)

    if largo_busqueda > largo_cadena:
        return False

    # Comparo carácter por carácter
    for i in range(largo_busqueda):
        if cadena[i] != busqueda[i]:
            return False

    return True

def buscar_por_apellido(lista_participantes: list, matriz_votos: list, busqueda: str) -> bool:
    encontrado = False

    print("\n--- RESULTADOS DE LA BÚSQUEDA ---")

    for i in range(len(lista_participantes)):

        apellido = obtener_apellido(lista_participantes[i])

        if comparar_caracteres(apellido, busqueda):

            mostrar_calificacion(lista_participantes, matriz_votos, i)
            encontrado = True

    if encontrado == False:
        print("No se encontraron participantes con ese apellido.")

    return encontrado





#################################

def burbujeo_mayor_a_menor(lista: list) -> None:
    """
    Ordena un array numérico de MAYOR a MENOR usando metodo de ordenamiento burbujeo
    """
    for i in range(len(lista) - 1):
        for j in range(len(lista) - 1 - i):
            if lista[j] < lista[j + 1]: 
                aux = lista[j]
                lista[j] = lista[j + 1]
                lista[j + 1] = aux
    
                            

    