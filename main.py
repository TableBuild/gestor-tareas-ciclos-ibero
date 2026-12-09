from gestor import GestorAcademico


def mostrar_menu() -> None:
    print("\n==============================================")
    print("  GESTOR DE TAREAS Y CICLOS ACADÉMICOS v2.0")
    print("==============================================")
    print("1. Listar todas las tareas")
    print("2. Registrar nueva tarea académica (HU-02)")
    print("3. Filtrar tareas por estado o prioridad (HU-01)")
    print("4. Exportar listado a archivo CSV (HU-04)")
    print("5. Ver resumen estadístico del ciclo (HU-05)")
    print("6. Eliminar tarea con auditoría (HU-03)")
    print("0. Salir")
    print("==============================================")


def ejecutar_cli() -> None:
    gestor = GestorAcademico()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            tareas = gestor.listar_tareas()
            if not tareas:
                print("\nNo hay tareas registradas en el ciclo actual.")
            else:
                print("\n--- LISTADO DE TAREAS ---")
                for t in tareas:
                    print(
                        f"[{t.id}] {t.titulo} | {t.asignatura} | Ciclo: {t.ciclo} | "
                        f"Límite: {t.fecha_limite or 'N/A'} | Prioridad: {t.prioridad} | Estado: {t.estado}"
                    )

        elif opcion == "2":
            print("\n--- REGISTRAR NUEVA TAREA ---")
            titulo = input("Título de la tarea: ")
            asignatura = input("Asignatura: ")
            ciclo = input("Ciclo académico [Ciclo General]: ") or "Ciclo General"
            fecha_limite = input("Fecha límite (YYYY-MM-DD): ")
            prioridad = input("Prioridad (Alta / Media / Baja) [Media]: ") or "Media"
            try:
                tarea = gestor.agregar_tarea(titulo, asignatura, ciclo, fecha_limite, prioridad)
                print(f"\nTarea registrada exitosamente con ID #{tarea.id}.")
            except ValueError as error:
                print(f"\nError de validación: {error}")

        elif opcion == "3":
            print("\n--- FILTRAR TAREAS ---")
            print("1. Filtrar por estado (pendiente / en_progreso / completada)")
            print("2. Filtrar por prioridad (Alta / Media / Baja)")
            criterio = input("Seleccione criterio: ").strip()
            if criterio == "1":
                valor = input("Ingrese el estado a buscar: ")
                resultados = gestor.filtrar_tareas(estado=valor)
            elif criterio == "2":
                valor = input("Ingrese la prioridad a buscar: ")
                resultados = gestor.filtrar_tareas(prioridad=valor)
            else:
                print("Criterio no válido.")
                continue

            if not resultados:
                print("\nNo se encontraron tareas con ese criterio.")
            else:
                for t in resultados:
                    print(f"[{t.id}] {t.titulo} ({t.asignatura}) - {t.prioridad} | {t.estado}")

        elif opcion == "4":
            ruta = gestor.exportar_reporte_csv()
            print(f"\nReporte exportado correctamente en: {ruta}")

        elif opcion == "5":
            stats = gestor.obtener_estadisticas()
            print("\n--- RESUMEN ESTADÍSTICO DEL CICLO ---")
            print(f"Total de tareas:         {stats['total']}")
            print(f"Pendientes:              {stats['pendientes']}")
            print(f"En progreso:             {stats['en_progreso']}")
            print(f"Completadas:             {stats['completadas']}")
            print(f"Tareas vencidas:         {stats['vencidas']}")
            print(f"Porcentaje cumplimiento: {stats['porcentaje_cumplimiento']}%")

        elif opcion == "6":
            try:
                tarea_id = int(input("\nIngrese el ID de la tarea a eliminar: "))
            except ValueError:
                print("El ID debe ser un número entero.")
                continue

            tarea = gestor.buscar_tarea_por_id(tarea_id)
            if not tarea:
                print(f"No existe una tarea con ID #{tarea_id}.")
                continue

            confirmar = input(f"¿Confirma eliminar '{tarea.titulo}'? (S/N): ").strip().upper()
            if confirmar == "S":
                gestor.eliminar_tarea(tarea_id)
                print("Tarea eliminada y registrada en auditoria.log.")
            else:
                print("Operación cancelada.")

        elif opcion == "0":
            print("\nFinalizando Gestor de Tareas y Ciclos Académicos. ¡Hasta pronto!")
            break
        else:
            print("\nOpción no válida. Intente nuevamente.")


if __name__ == "__main__":
    ejecutar_cli()