import os
import tempfile
import unittest
from gestor import GestorAcademico
from storage import RepositorioTareas


class TestGestorAcademicoReingenieria(unittest.TestCase):
    """Pruebas unitarias de regresión tras la reingeniería de arquitectura v2.0."""

    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.ruta_json = os.path.join(self.temp_dir.name, "test_tareas.json")
        self.ruta_csv = os.path.join(self.temp_dir.name, "test_reporte.csv")
        self.ruta_log = os.path.join(self.temp_dir.name, "test_auditoria.log")
        self.repo = RepositorioTareas(self.ruta_json, self.ruta_csv, self.ruta_log)
        self.gestor = GestorAcademico(self.repo)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_agregar_y_listar_tarea(self) -> None:
        tarea = self.gestor.agregar_tarea(
            "Taller Reingeniería", "Mantenimiento de Software", "Ciclo 2", "2026-12-10", "Alta"
        )
        self.assertEqual(tarea.id, 1)
        self.assertEqual(tarea.estado, "pendiente")
        self.assertEqual(len(self.gestor.listar_tareas()), 1)

    def test_validacion_campos_obligatorios(self) -> None:
        with self.assertRaises(ValueError):
            self.gestor.agregar_tarea("", "Mantenimiento de Software")

    def test_filtrar_por_prioridad(self) -> None:
        self.gestor.agregar_tarea("Tarea A", "Base de Datos", prioridad="Alta")
        self.gestor.agregar_tarea("Tarea B", "Ingeniería Web", prioridad="Baja")
        altas = self.gestor.filtrar_tareas(prioridad="Alta")
        self.assertEqual(len(altas), 1)
        self.assertEqual(altas[0].titulo, "Tarea A")

    def test_estadisticas_y_vencimiento(self) -> None:
        self.gestor.agregar_tarea("Tarea Vencida", "Software", fecha_limite="2026-01-15")
        self.gestor.agregar_tarea("Tarea Vigente", "Software", fecha_limite="2026-12-30")
        stats = self.gestor.obtener_estadisticas(fecha_referencia="2026-12-01")
        self.assertEqual(stats["total"], 2)
        self.assertEqual(stats["vencidas"], 1)
        self.assertEqual(stats["porcentaje_cumplimiento"], 0.0)

    def test_eliminar_con_auditoria(self) -> None:
        t = self.gestor.agregar_tarea("Tarea Borrable", "Pruebas")
        eliminada = self.gestor.eliminar_tarea(t.id)
        self.assertIsNotNone(eliminada)
        self.assertEqual(len(self.gestor.listar_tareas()), 0)
        self.assertTrue(os.path.exists(self.ruta_log))
        with open(self.ruta_log, "r", encoding="utf-8") as f:
            contenido = f.read()
        self.assertIn("Tarea Borrable", contenido)


if __name__ == "__main__":
    unittest.main()
