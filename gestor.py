Python
from typing import Dict, List, Optional, Any
from models import Tarea
from storage import RepositorioTareas


class GestorAcademico:
    """Servicio de lógica de negocio para la gestión de tareas y ciclos académicos."""

    def __init__(self, repositorio: Optional[RepositorioTareas] = None) -> None:
        self.repositorio = repositorio or RepositorioTareas()

    def listar_tareas(self) -> List[Tarea]:
        return self.repositorio.cargar_tareas()

    def agregar_tarea(
        self,
        titulo: str,
        asignatura: str,
        ciclo: str = "Ciclo General",
        fecha_limite: str = "",
        prioridad: str = "Media",
    ) -> Tarea:
        tareas = self.repositorio.cargar_tareas()
        nuevo_id = max((t.id for t in tareas), default=0) + 1
        nueva_tarea = Tarea(
            id=nuevo_id,
            titulo=titulo,
            asignatura=asignatura,
            ciclo=ciclo,
            fecha_limite=fecha_limite,
            prioridad=prioridad,
            estado="pendiente",
        )
        tareas.append(nueva_tarea)
        self.repositorio.guardar_tareas(tareas)
        return nueva_tarea

    def filtrar_tareas(
        self, estado: Optional[str] = None, prioridad: Optional[str] = None
    ) -> List[Tarea]:
        tareas = self.repositorio.cargar_tareas()
        if estado:
            tareas = [t for t in tareas if t.estado.lower() == estado.strip().lower()]
        if prioridad:
            tareas = [t for t in tareas if t.prioridad.lower() == prioridad.strip().lower()]
        return tareas

    def exportar_reporte_csv(self) -> str:
        tareas = self.repositorio.cargar_tareas()
        return self.repositorio.exportar_csv(tareas)

    def obtener_estadisticas(self, fecha_referencia: Optional[str] = None) -> Dict[str, Any]:
        tareas = self.repositorio.cargar_tareas()
        total = len(tareas)
        pendientes = sum(1 for t in tareas if t.estado == "pendiente")
        en_progreso = sum(1 for t in tareas if t.estado == "en_progreso")
        completadas = sum(1 for t in tareas if t.estado == "completada")
        vencidas = sum(1 for t in tareas if t.esta_vencida(fecha_referencia))
        porcentaje = round((completadas / total) * 100, 2) if total > 0 else 0.0

        return {
            "total": total,
            "pendientes": pendientes,
            "en_progreso": en_progreso,
            "completadas": completadas,
            "vencidas": vencidas,
            "porcentaje_cumplimiento": porcentaje,
        }

    def buscar_tarea_por_id(self, tarea_id: int) -> Optional[Tarea]:
        for tarea in self.repositorio.cargar_tareas():
            if tarea.id == tarea_id:
                return tarea
        return None

    def eliminar_tarea(self, tarea_id: int) -> Optional[Tarea]:
        tareas = self.repositorio.cargar_tareas()
        tarea_encontrada = next((t for t in tareas if t.id == tarea_id), None)
        if not tarea_encontrada:
            return None
        tareas_restantes = [t for t in tareas if t.id != tarea_id]
        self.repositorio.guardar_tareas(tareas_restantes)
        self.repositorio.registrar_auditoria(tarea_encontrada, accion="ELIMINACION")
        return tarea_encontrada
