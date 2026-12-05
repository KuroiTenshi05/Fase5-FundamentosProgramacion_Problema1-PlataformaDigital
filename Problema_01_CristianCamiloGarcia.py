#-------------------------------------------------------------
# Nombre: Cristian Camilo Garcia Rojas
# Grupo: 213022_291
# Programa: Ingeniería de Sistemas
#-------------------------------------------------------------

# Matriz con la información de los clientes:
clientes = [
    ["Cliente 1", 250, 12],
    ["Cliente 2", 45, 2],
    ["Cliente 3", 120, 6],
    ["Cliente 4", 300, 15],
    ["Cliente 5", 80, 4]
]

# Función para clasificar el nivel de compromiso:
def clasificar_compromiso(duracion, clics):
    """
    Determina el nivel de compromiso de un cliente
    según la duración de la sesión y la cantidad de clics.
    """

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Recorrido de la matriz y generación del informe:
print("INFORME DE NIVEL DE COMPROMISO DE CLIENTES\n")

for cliente in clientes:

    nombre = cliente[0]
    duracion = cliente[1]
    clics = cliente[2]

    nivel = clasificar_compromiso(duracion, clics)

    print(f"Cliente: {nombre}")
    print(f"Duración de sesión: {duracion} segundos")
    print(f"Cantidad de clics: {clics}")
    print(f"Nivel de compromiso: {nivel}")
    print("-" * 40)