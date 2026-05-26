UMBRAL_APROBACION = 5.0


def calcular_promedio(calificaciones):
    if not calificaciones:
        return 0
    return sum(calificaciones) / len(calificaciones)


def obtener_aprobadas_reprobadas(materias, calificaciones):
    aprobadas = []
    reprobadas = []

    for i in range(len(materias)):
        registro = [materias[i], calificaciones[i]]
        if calificaciones[i] >= UMBRAL_APROBACION:
            aprobadas.append(registro)
        else:
            reprobadas.append(registro)

    return aprobadas, reprobadas


def obtener_mayor_menor(materias, calificaciones):
    indice_mayor = 0
    indice_menor = 0

    for i in range(1, len(calificaciones)):
        if calificaciones[i] > calificaciones[indice_mayor]:
            indice_mayor = i
        if calificaciones[i] < calificaciones[indice_menor]:
            indice_menor = i

    materia_mayor = [materias[indice_mayor], calificaciones[indice_mayor]]
    materia_menor = [materias[indice_menor], calificaciones[indice_menor]]
    return materia_mayor, materia_menor
