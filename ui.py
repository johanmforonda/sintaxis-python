from logica import (
    UMBRAL_APROBACION,
    calcular_promedio,
    obtener_aprobadas_reprobadas,
    obtener_mayor_menor,
)


def solicitar_nombre_materia():
    while True:
        nombre = input("Ingrese el nombre de la materia: ").strip()
        if nombre:
            return nombre
        print("El nombre de la materia no puede estar vacio.")


def solicitar_calificacion():
    while True:
        entrada = input("Ingrese la calificacion (0 a 10): ").strip()
        try:
            calificacion = float(entrada)
            if 0 <= calificacion <= 10:
                return calificacion
            print("La calificacion debe estar entre 0 y 10.")
        except ValueError:
            print("Entrada invalida. Debe ingresar un numero.")


def desea_continuar():
    while True:
        respuesta = input("Desea agregar otra materia? (s/n): ").strip().lower()
        if respuesta in ("s", "si"):
            return True
        if respuesta in ("n", "no"):
            return False
        print("Respuesta invalida. Escriba 's' para si o 'n' para no.")


def ingresar_materias():
    materias = []
    calificaciones = []

    print("Registro de materias y calificaciones")
    print("--------------------------------------")

    while True:
        materia = solicitar_nombre_materia()
        calificacion = solicitar_calificacion()

        materias.append(materia)
        calificaciones.append(calificacion)

        if not desea_continuar():
            break

    return materias, calificaciones


def mostrar_lista(titulo, registros):
    print(titulo)
    if not registros:
        print("  No hay materias en esta categoria.")
        return

    for materia, calificacion in registros:
        print(f"  - {materia}: {calificacion:.2f}")


def mostrar_resumen(materias, calificaciones):
    promedio = calcular_promedio(calificaciones)
    aprobadas, reprobadas = obtener_aprobadas_reprobadas(materias, calificaciones)
    materia_mayor, materia_menor = obtener_mayor_menor(materias, calificaciones)

    print("\nResumen final")
    print("-------------")
    print("Materias ingresadas:")
    for i in range(len(materias)):
        print(f"  - {materias[i]}: {calificaciones[i]:.2f}")

    print(f"\nPromedio general: {promedio:.2f}")
    print(f"Umbral de aprobacion: {UMBRAL_APROBACION:.1f}")

    print()
    mostrar_lista("Materias aprobadas:", aprobadas)
    print()
    mostrar_lista("Materias reprobadas:", reprobadas)

    print("\nCalificacion mas alta:")
    print(f"  - {materia_mayor[0]}: {materia_mayor[1]:.2f}")

    print("\nCalificacion mas baja:")
    print(f"  - {materia_menor[0]}: {materia_menor[1]:.2f}")
