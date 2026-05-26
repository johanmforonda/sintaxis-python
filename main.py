from ui import ingresar_materias, mostrar_resumen


def main():
    materias, calificaciones = ingresar_materias()
    mostrar_resumen(materias, calificaciones)


main()
