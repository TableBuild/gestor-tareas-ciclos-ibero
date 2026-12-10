# Historias de Usuario (HU) e Historias Técnicas de Reingeniería (HTR)

## Gestor de Tareas y Ciclos Académicos (`v2.0` — Reingeniería CLI en Python)

Este documento presenta las **Historias de Usuario Funcionales (HU-01 a HU-05)** preservadas en el proyecto *Gestor de Tareas y Ciclos Académicos*, así como las **Historias Técnicas de Reingeniería (HTR-01 a HTR-06)** ejecutadas durante la Unidad 3 para migrar el sistema hacia una arquitectura modular desacoplada de cuatro capas.

Las historias funcionales se encuentran organizadas cronológicamente de acuerdo con el ciclo de vida de los datos dentro del sistema:

**Creación → Consulta y filtrado → Exportación → Análisis estadístico → Eliminación con auditoría**

---

## 1. Matriz de Historias de Usuario Funcionales (Preservadas en `v2.0`)

| ID | Clave | Título | Historia de Usuario | Criterios de aceptación | Prioridad | Estimación | Responsable |
|------|------|------|------|------|------|------|------|
| **HU-02** | GTC-01 | Registro de una nueva tarea académica | **Como** estudiante de ingeniería de software, **quiero** registrar una nueva tarea académica ingresando título, asignatura, ciclo académico, fecha límite y prioridad, **para** mantener organizados mis entregables universitarios dentro del sistema. | 1. El sistema asigna automáticamente un identificador numérico consecutivo.<br>2. El estado inicial de la tarea es `pendiente`.<br>3. Se valida en `Tarea.__post_init__` (`models.py`) que el título y la asignatura no estén vacíos.<br>4. La información se almacena en `tareas.json` mediante `RepositorioTareas`.<br>5. La funcionalidad está disponible mediante la Opción 2 del menú principal. | Alta | 3 pts | Mariana González Calderón |
| **HU-01** | GTC-02 | Filtrado de tareas por estado y prioridad | **Como** estudiante universitario, **quiero** filtrar mis tareas por estado o prioridad, **para** identificar rápidamente las actividades que requieren atención inmediata. | 1. Permite filtrar por estado (`pendiente`, `en_progreso`, `completada`).<br>2. Permite filtrar por prioridad (`Alta`, `Media`, `Baja`).<br>3. Solo se muestran las tareas que coinciden con el criterio seleccionado.<br>4. Si no existen coincidencias, el sistema informa al usuario sin finalizar la ejecución del programa. | Alta | 3 pts | Omar Dario Mesa Gomez |
| **HU-04** | GTC-03 | Exportación de tareas del ciclo a formato CSV | **Como** estudiante organizado, **quiero** exportar las tareas registradas a un archivo CSV, **para** analizarlas, compartirlas o utilizarlas en aplicaciones de hoja de cálculo. | 1. El sistema genera el archivo `reporte_ciclo.csv` mediante `RepositorioTareas.exportar_csv()`.<br>2. El archivo contiene los encabezados completos (`id`, `titulo`, `asignatura`, `ciclo`, `fecha_limite`, `prioridad`, `estado`).<br>3. La exportación se realiza con codificación `UTF-8-SIG`.<br>4. El archivo exportado es ignorado por Git mediante `.gitignore`. | Media | 2 pts | Omar Dario Mesa Gomez / Mariana González Calderón |
| **HU-05** | GTC-04 | Resumen estadístico de avance del ciclo académico | **Como** estudiante que monitorea su desempeño académico, **quiero** visualizar estadísticas de mis tareas, **para** conocer mi nivel de cumplimiento y detectar actividades pendientes o vencidas. | 1. Muestra el número total de tareas registradas.<br>2. Muestra la cantidad de tareas por estado.<br>3. Calcula el porcentaje de cumplimiento.<br>4. Identifica tareas vencidas comparando `fecha_limite` con la fecha actual mediante `Tarea.esta_vencida()`.<br>5. Gestiona correctamente escenarios sin tareas registradas. | Media | 3 pts | Elian Felipe Gómez Recalde |
| **HU-03** | GTC-05 | Eliminación segura de tareas con auditoría | **Como** usuario del sistema, **quiero** eliminar una tarea mediante confirmación previa y registrar la acción en un archivo de auditoría, **para** conservar la trazabilidad de los cambios realizados. | 1. Solicita confirmación `(S/N)` antes de eliminar una tarea.<br>2. Muestra el título asociado al ID seleccionado.<br>3. Registra fecha, hora, ID y título en `auditoria.log` mediante `RepositorioTareas.registrar_auditoria()`.<br>4. Informa cuando el ID ingresado no existe.<br>5. La eliminación se ejecuta únicamente tras la confirmación del usuario. | Baja | 2 pts | Elian Felipe Gómez Recalde |

---

## 2. Matriz de Historias Técnicas de Reingeniería (`HTR-01` a `HTR-06`)

| ID | Clave | Título Técnico | Rama Independiente (1:1) | Entregable y Criterios de Aceptación | Prioridad | Estimación | Responsable |
|------|------|------|------|------|------|------|------|
| **HTR-01** | REING-01 | Modelado de dominio tipado (`models.py`) | `feature/htr01-modelo-dominio` | 1. Crea la clase `@dataclass Tarea` con validación automática en `__post_init__`.<br>2. Implementa `esta_vencida()`, `to_dict()` y `from_dict()`.<br>3. Integrado en `main` mediante **PR #4 (`Merged`)**. | Alta | 3 pts | Omar Dario Mesa Gomez |
| **HTR-02** | REING-02 | Desacoplamiento de capa de persistencia (`storage.py`) | `feature/htr02-capa-persistencia` | 1. Implementa `RepositorioTareas` bajo el Patrón Repositorio.<br>2. Aísla lectura/escritura JSON, exportación CSV y registro en `auditoria.log`.<br>3. Integrado en `main` mediante **PR #5 (`Merged`)**. | Alta | 3 pts | Mariana González Calderón |
| **HTR-03** | REING-03 | Refactorización del servicio de negocio (`gestor.py`) | `feature/htr03-servicio-negocio` | 1. Reestructura `GestorAcademico` operando exclusivamente con objetos `Tarea`.<br>2. Elimina llamadas a `print()` e I/O directo en disco dentro de la lógica de negocio.<br>3. Integrado en `main` mediante **PR #6 (`Merged`)**. | Alta | 3 pts | Elian Felipe Gómez Recalde |
| **HTR-04** | REING-04 | Desacoplamiento de la interfaz CLI (`main.py`) | `feature/htr04-interfaz-cli` | 1. Adapta `main.py` como capa exclusiva de presentación por consola (`v2.0`).<br>2. Delega toda validación y operación a `GestorAcademico`.<br>3. Integrado en `main` mediante **PR #7 (`Merged`)**. | Media | 2 pts | Omar Dario Mesa Gomez |
| **HTR-05** | REING-05 | Suite de pruebas unitarias de regresión (`test_gestor.py`) | `feature/htr05-pruebas-unitarias` | 1. Implementa 5 pruebas unitarias automatizadas con `unittest` y `tempfile`.<br>2. Verifica registro, validación, filtrado, vencimientos y auditoría (`OK`).<br>3. Integrado en `main` mediante **PR #8 (`Merged`)**. | Alta | 3 pts | Elian Felipe Gómez Recalde |
| **HTR-06** | REING-06 | Redocumentación técnica y limpieza de configuración | `feature/htr06-redocumentacion` | 1. Actualiza `README.md` e `HISTORIAS_USUARIO.md` acorde con la arquitectura `v2.0`.<br>2. Amplía `.gitignore` excluyendo accesos directos (`*.lnk`).<br>3. Integración en `main` mediante **PR #9**. | Media | 2 pts | Mariana González Calderón |

---

## Resumen de Priorización

| Prioridad | Historias Funcionales (HU) | Historias Técnicas (HTR) | Total |
|------------|:------------:|:------------:|:------------:|
| Alta | 2 | 4 | 6 |
| Media | 2 | 2 | 4 |
| Baja | 1 | 0 | 1 |

---

## Equipo de Desarrollo y Trazabilidad en GitHub

| Integrante | Usuario GitHub | Responsabilidades Funcionales (HU) | Historias Técnicas de Reingeniería (HTR) |
|-------------|-------------|------------------|------------------|
| Omar Dario Mesa Gomez | `TableBuild` | Filtrado de tareas (`HU-01`) y exportación CSV (`HU-04`) | `HTR-01` (`models.py`) y `HTR-04` (`main.py`) |
| Mariana González Calderón | `Mari-anita` | Registro de tareas (`HU-02`) y exportación CSV (`HU-04`) | `HTR-02` (`storage.py`) y `HTR-06` (Redocumentación `v2.0`) |
| Elian Felipe Gómez Recalde | `Pipegomez23` | Resumen estadístico (`HU-05`) y auditoría de eliminación (`HU-03`) | `HTR-03` (`gestor.py`) y `HTR-05` (`test_gestor.py`) |

---

## Observaciones

- Las historias funcionales fueron definidas bajo el formato **Como / Quiero / Para** y mantienen intacto su comportamiento externo tras la reingeniería.

- Las historias técnicas (`HTR-01` a `HTR-06`) siguen una granularidad atómica **1:1** (cada historia en su propia rama independiente, *commit* y *Pull Request* hacia `main`).

- La separación por capas reduce la complejidad ciclomática individual a valores $V(G) \le 4$ y permite ejecutar pruebas unitarias aisladas sin alterar los datos reales de ejecución.