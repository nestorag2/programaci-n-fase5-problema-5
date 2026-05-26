# Fase 5 - Problema 5
# Cálculo de horas semanales trabajadas por recurso

def calcular_total_horas(horas):
    """
    Función que recibe una lista con las horas trabajadas
    de lunes a viernes y retorna la suma total semanal.
    """
    total = sum(horas)
    return total


def clasificar_jornada(total_horas):
    """
    Función que clasifica la jornada laboral.
    Si el total de horas es mayor a 40, se considera sobretiempo.
    Si es menor o igual a 40, se considera horario estándar o inferior.
    """
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario Estándar o inferior"


def mostrar_resultados(matriz_recursos):
    """
    Función que recorre la matriz, calcula el total de horas
    por recurso y muestra la clasificación de la jornada.
    """
    print("REPORTE DE HORAS SEMANALES")
    print("-" * 60)
    print("Recurso\t\tTotal Horas\tClasificación")
    print("-" * 60)

    for recurso in matriz_recursos:
        nombre = recurso[0]
        horas = recurso[1:]

        total = calcular_total_horas(horas)
        clasificacion = clasificar_jornada(total)

        print(f"{nombre}\t\t{total}\t\t{clasificacion}")


# Matriz con 4 recursos y horas trabajadas de lunes a viernes
# Formato: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

matriz = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 8, 8, 9],
    ["Luisa", 7, 8, 7, 8, 7],
    ["Pedro", 10, 8, 9, 8, 7]
]

# Llamado de la función principal
mostrar_resultados(matriz)