# Gestor de Tareas y Ciclos Académicos (`v2.0` — Reingeniería CLI en Python)

Proyecto colaborativo evolucionado mediante **Reingeniería de Software** para la asignatura **Mantenimiento de Software (Unidad 3)** del programa de **Ingeniería de Software** de la **Corporación Universitaria Iberoamericana**.

---

## Descripción

Herramienta de línea de comandos (CLI) desarrollada en Python estándar para la planificación, organización y seguimiento de tareas académicas por sprint. Tras aplicar ingeniería inversa y reestructuración arquitectónica sobre la versión inicial (`v1.0`), el sistema separa de forma limpia el modelo de dominio, la persistencia en archivos, la lógica de negocio y la interfaz de consola, incorporando pruebas unitarias automatizadas de regresión sin dependencias externas.

---

## Características (`HU-01` a `HU-05`)

- **Listado detallado de tareas:** Visualización de ID, título, asignatura, ciclo, fecha límite, prioridad y estado.
- **Registro de nuevas tareas (`HU-02`):** Asignación automática de ID consecutivo, validación de campos obligatorios en dominio y persistencia en `tareas.json`.
- **Filtrado avanzado (`HU-01`):** Búsqueda por estado (`pendiente`, `en_progreso`, `completada`) o prioridad (`Alta`, `Media`, `Baja`).
- **Exportación tabular (`HU-04`):** Generación de reportes en formato CSV (`reporte_ciclo.csv`) con codificación `UTF-8-SIG`.
- **Resumen estadístico del ciclo (`HU-05`):** Cálculo de porcentaje de cumplimiento y detección automática de tareas vencidas.
- **Eliminación segura con auditoría (`HU-03`):** Borrado previa confirmación `(S/N)` y registro cronológico de trazabilidad en `auditoria.log`.
- **Arquitectura modular y testeable (`v2.0`):** Baja complejidad ciclomática ($V(G) \le 4$) y suite de pruebas unitarias automatizadas con `unittest`.

---

## Requisitos

- Python 3.10 o superior (soporte de anotaciones de tipo modernas).
- No requiere librerías ni dependencias externas (100 % biblioteca estándar de Python).

---

## Ejecución y Pruebas

### Ejecutar la aplicación principal

```bash
python main.py
```

### Ejecutar la suite de pruebas unitarias (`unittest`)

```bash
python -m unittest -v
```

---

## Estructura del Proyecto (`v2.0`)

```text
gestor-tareas-ciclos-ibero/
│
├── models.py           # Capa de Dominio: Entidad Tarea (@dataclass) y validaciones
├── storage.py          # Capa de Persistencia: RepositorioTareas (JSON, CSV y .log)
├── gestor.py           # Capa de Negocio: Servicio GestorAcademico (sin I/O en consola)
├── main.py             # Capa de Presentación: Interfaz CLI interactiva
├── test_gestor.py      # Suite de Pruebas Unitarias automatizadas (unittest)
├── HISTORIAS_USUARIO.md # Trazabilidad de Historias Funcionales (HU) y Técnicas (HTR)
├── README.md           # Documentación técnica del proyecto
└── .gitignore          # Exclusión de caché, archivos dinámicos y accesos directos
```

---

## Tecnologías y Metodología Utilizadas

- Python 3 (Programación Orientada a Objetos, `@dataclass`, `csv`, `json`, `unittest`)
- Arquitectura por capas y Patrón Repositorio
- Control de versiones distribuido con **Git** y **GitHub** (flujo de ramas atómicas 1:1 y *Pull Requests*)
- Interfaz de línea de comandos (CLI)

---

## Documentación

La documentación funcional y técnica del proyecto se encuentra en los siguientes archivos:

- **HISTORIAS_USUARIO.md**: Contiene las 5 historias de usuario funcionales (`HU-01` a `HU-05`), las 6 historias técnicas de reingeniería (`HTR-01` a `HTR-06`), criterios de aceptación y matriz de trazabilidad.
- **README.md**: Presenta la descripción general, arquitectura modular `v2.0`, requisitos, ejecución y pruebas del proyecto.

---

## Autores

- **Elian Felipe Gómez Recalde** (`Pipegomez23`)
- **Mariana González Calderón** (`Mari-anita`)
- **Omar Dario Mesa Gomez** (`TableBuild`)

**Ingeniería de Software**

**Corporación Universitaria Iberoamericana**

---

## Objetivo Académico

Aplicar la técnica de **Reingeniería de Software** (SWEBOK V3.0) mediante ingeniería inversa, análisis de complejidad ciclomática, desacoplamiento por capas, pruebas unitarias de regresión, redocumentación técnica y gestión colaborativa de ramas independientes en Git/GitHub.

---

## Licencia

Proyecto desarrollado con fines académicos para la asignatura **Mantenimiento de Software** de la **Corporación Universitaria Iberoamericana**.