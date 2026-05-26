UMBRAL_APROBACION = 5.0


def ingresar_calificaciones():
    materias = []
    calificaciones = []

    print("Calculadora de promedios")
    print("------------------------")

    while True:
        nombre = input("Ingrese el nombre de la materia: ").strip()

        if nombre == "":
            print("El nombre de la materia no puede estar vacio.")
            continue

        while True:
            entrada = input("Ingrese la calificacion (0 a 10): ").strip()

            try:
                calificacion = float(entrada)
                if 0 <= calificacion <= 10:
                    break
                print("La calificacion debe estar entre 0 y 10.")

            except ValueError:
                print("Entrada invalida. Debe ingresar un numero.")

        materias.append(nombre)
        calificaciones.append(calificacion)

        while True:
            continuar = input("Desea continuar ingresando materias? (s/n): ").strip().lower()
            if continuar in ("s", "si"):
                break
            if continuar in ("n", "no"):
                return materias, calificaciones

def calcular_promedio(calificaciones):
    if len(calificaciones) == 0:
        return 0
    return sum(calificaciones) / len(calificaciones)


def determinar_estado(calificaciones, umbral=UMBRAL_APROBACION):
    indices_aprobadas = []
    indices_reprobadas = []

    for i in range(len(calificaciones)):
        if calificaciones[i] >= umbral:
            indices_aprobadas.append(i)
        else:
            indices_reprobadas.append(i)

    return indices_aprobadas, indices_reprobadas


def encontrar_extremos(calificaciones):
    if len(calificaciones) == 0:
        return None, None

    indice_mayor = 0
    indice_menor = 0

    for i in range(1, len(calificaciones)):
        if calificaciones[i] > calificaciones[indice_mayor]:
            indice_mayor = i
        if calificaciones[i] < calificaciones[indice_menor]:
            indice_menor = i

    return indice_mayor, indice_menor


def mostrar_materias_por_indices(titulo, materias, calificaciones, indices):
    print(titulo)

    if len(indices) == 0:
        print("  No hay materias en esta categoria.")
        return

    for indice in indices:
        print(f"  - {materias[indice]}: {calificaciones[indice]:.2f}")


def main():
    materias, calificaciones = ingresar_calificaciones()

    print("\nResumen final")
    print("-------------")

    if len(materias) == 0:
        print("No se ingresaron materias.")
        print("Gracias por usar la calculadora de promedios. Hasta pronto.")
        return

    promedio = calcular_promedio(calificaciones)
    aprobadas, reprobadas = determinar_estado(calificaciones)
    indice_mayor, indice_menor = encontrar_extremos(calificaciones)

    print("Todas las materias:")
    for i in range(len(materias)):
        print(f"  - {materias[i]}: {calificaciones[i]:.2f}")

    print(f"\nPromedio general: {promedio:.2f}")
    print(f"Umbral de aprobacion: {UMBRAL_APROBACION:.1f}")

    print()
    mostrar_materias_por_indices("Materias aprobadas:", materias, calificaciones, aprobadas)

    print()
    mostrar_materias_por_indices("Materias reprobadas:", materias, calificaciones, reprobadas)

    print("\nMateria con mejor calificacion:")
    print(f"  - {materias[indice_mayor]}: {calificaciones[indice_mayor]:.2f}")

    print("\nMateria con peor calificacion:")
    print(f"  - {materias[indice_menor]}: {calificaciones[indice_menor]:.2f}")

    print("\nGracias por usar la calculadora de promedios. Hasta pronto.")


if __name__ == "__main__":
    main()
