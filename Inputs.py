#funciones de validacion e ingreso de datos

def contar_espacios(cadena: str) -> int:
    """
    Cuenta espacios de la cadena utilizando codigo ASCII
    """
    contador = 0
    for caracter in cadena:
        if ord(caracter) == 32: 
            contador += 1
    return contador

def contar_caracteres_nombre(cadena: str, indice_espacio: int) -> int:
    """
        Cuenta los caracteres del nombre
    """
    contador = 0
    for i in range(indice_espacio):
        contador += 1
    return contador

def contar_caracteres_apellido(cadena: str, indice_espacio: int) -> int:
    """
        Cuenta los caracteres del apellido
    """
    contador = 0
    largo_total = 0

    for c in cadena:
        largo_total += 1

    for i in range(indice_espacio + 1, largo_total):
        contador += 1

    return contador

def validar_nombre_apellido(nombre_apellido: str) -> str:
    """
        Recibe el nombre que escribe el usuario
        Valida que los datos esten bien ingresados
    """
    while True:

        # cuenta que haya 1 solo espacio
        if contar_espacios(nombre_apellido) != 1:
            print("ERROR: El nombre y apellido deben estar separados por 1 solo espacio")
            nombre_apellido = input("Reingrese nombre y apellido: ")
            continue

        # Buscar la posición del espacio
        indice_espacio = -1
        indice = 0
        for caracter in nombre_apellido:
            if ord(caracter) == 32:  
                indice_espacio = indice
                break
            indice += 1

        contador_nombre = contar_caracteres_nombre(nombre_apellido, indice_espacio)
        contador_apellido = contar_caracteres_apellido(nombre_apellido, indice_espacio)

        if contador_nombre < 3 or contador_apellido < 3:
            print("ERROR: El nombre y el apellido deben tener al menos 3 caracteres cada uno")
            nombre_apellido = input("Reingrese nombre y apellido: ")
            continue

        return nombre_apellido


def cargar_nombres(cantidad_participantes: int, lista_nombres: list) -> bool:
    """
        Pide al usuario que ingrese el nombre, lo valida con funcion y lo carga
    """

    i = 0
    while i < cantidad_participantes:
        entrada = input(f"Ingrese el nombre y apellido del participante {i+1}: ")

        entrada_valida = validar_nombre_apellido(entrada)
        lista_nombres[i] = entrada_valida
        i += 1

    return True




############################

#VOTOS

def cargar_votos(matriz_votos:list, lista_nombres_participantes:list) -> bool:
    for fila in range(len(matriz_votos)):

        if type(matriz_votos[fila]) == list:
            print(f"Cargando votos del participante {fila + 1}: {lista_nombres_participantes[fila]}")

        for columna in range(len(matriz_votos[fila])):

            while True:
                nota = int(input(f"Ingrese el voto del jurado {columna + 1} (1-10): "))

                if nota < 1 or nota > 10:
                    print("ERROR: reingrese puntaje (del 1 al 10)")
                else:
                    matriz_votos[fila][columna] = nota
                    break  

    return True


##################

def mostrar_nombre_apellido(nombre_completo:str) -> None:
    indice = -1

    # Buscar espacio
    for i in range(len(nombre_completo)):
        if nombre_completo[i] == " ":
            indice = i
            break

    # Extraer nombre
    nombre = ""
    for i in range(indice):
        nombre += nombre_completo[i]

    # Extraer apellido
    apellido = ""
    for i in range(indice + 1, len(nombre_completo)):
        apellido += nombre_completo[i]

    print(f"Nombre: {nombre}")
    print(f"Apellido: {apellido}")

    