from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Dict, Any

ESTADOS_VALIDOS = ("pendiente", "en_progreso", "completada")
PRIORIDADES_VALIDAS = ("Alta", "Media", "Baja")


@dataclass
class Tarea:
    """Modelo de dominio que representa una tarea académica dentro de un sprint."""
    id: int
    titulo: str
    asignatura: str
    ciclo: str = "Ciclo General"
    fecha_limite: str = ""
    prioridad: str = "Media"
    estado: str = "pendiente"

    def __post_init__(self) -> None:
        self.titulo = self.titulo.strip()
        self.asignatura = self.asignatura.strip()
        self.ciclo = self.ciclo.strip() or "Ciclo General"
        self.fecha_limite = self.fecha_limite.strip()

        if not self.titulo or not self.asignatura:
            raise ValueError("El título y la asignatura son campos obligatorios.")

        if self.prioridad not in PRIORIDADES_VALIDAS:
            self.prioridad = "Media"

        if self.estado not in ESTADOS_VALIDOS:
            self.estado = "pendiente"

    def esta_vencida(self, fecha_referencia: str | None = None) -> bool:
        """Determina si la tarea está vencida respecto a la fecha actual o una dada (YYYY-MM-DD)."""
        if self.estado == "completada" or not self.fecha_limite:
            return False
        hoy = fecha_referencia or datetime.now().strftime("%Y-%m-%d")
        return self.fecha_limite < hoy

    def to_dict(self) -> Dict[str, Any]:
        """Serializa la entidad a diccionario para almacenamiento JSON/CSV."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Tarea":
        """Reconstruye una instancia de Tarea a partir de un diccionario."""
        return cls(
            id=int(data["id"]),
            titulo=str(data.get("titulo", "")),
            asignatura=str(data.get("asignatura", "")),
            ciclo=str(data.get("ciclo", "Ciclo General")),
            fecha_limite=str(data.get("fecha_limite", "")),
            prioridad=str(data.get("prioridad", "Media")),
            estado=str(data.get("estado", "pendiente")),
        )