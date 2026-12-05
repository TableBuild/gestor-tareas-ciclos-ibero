import csv
import json
import os
from datetime import datetime
from typing import List
from models import Tarea


class RepositorioTareas:
    """Gestiona la persistencia en JSON, exportación CSV y registro de auditoría."""

    def __init__(
        self,
        ruta_json: str = "tareas.json",
        ruta_csv: str = "reporte_ciclo.csv",
        ruta_log: str = "auditoria.log",
    ) -> None:
        self.ruta_json = ruta_json
        self.ruta_csv = ruta_csv
        self.ruta_log = ruta_log

    def cargar_tareas(self) -> List[Tarea]:
        """Lee tareas.json y retorna una lista de objetos Tarea."""
        if not os.path.exists(self.ruta_json):
            return []

        try:
            with open(self.ruta_json, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)
                return [Tarea.from_dict(item) for item in datos]
        except (json.JSONDecodeError, KeyError, ValueError):
            return []

    def guardar_tareas(self, tareas: List[Tarea]) -> None:
        """Persiste la lista de objetos Tarea en formato JSON."""
        with open(self.ruta_json, "w", encoding="utf-8") as archivo:
            json.dump(
                [t.to_dict() for t in tareas],
                archivo,
                ensure_ascii=False,
                indent=4,
            )

    def exportar_csv(self, tareas: List[Tarea]) -> str:
        """Exporta el listado de tareas a un archivo CSV con codificación UTF-8."""
        campos = [
            "id",
            "titulo",
            "asignatura",
            "ciclo",
            "fecha_limite",
            "prioridad",
            "estado",
        ]

        with open(self.ruta_csv, "w", newline="", encoding="utf-8-sig") as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=campos)
            escritor.writeheader()

            for tarea in tareas:
                escritor.writerow(tarea.to_dict())

        return self.ruta_csv

    def registrar_auditoria(self, tarea: Tarea, accion: str = "ELIMINACION") -> None:
        """Registra una traza cronológica de auditoría en auditoria.log."""
        marca_tiempo = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        linea = (
            f"[{marca_tiempo}] {accion} | ID: {tarea.id} | "
            f"Título: {tarea.titulo} | Asignatura: {tarea.asignatura}\n"
        )

        with open(self.ruta_log, "a", encoding="utf-8") as archivo:
            archivo.write(linea)
