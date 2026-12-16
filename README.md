Aplicación Python para procesar, normalizar y gestionar albaranes recibidos de distintos gestores de residuos.

Objetivo

El proyecto permite procesar albaranes en PDF procedentes de distintos gestores, extraer su información, normalizar los datos y almacenarlos para su posterior consulta e integración con otros sistemas.

Cada gestor tendrá su propio directorio de entrada y un punto de ejecución específico. El procesamiento y la lógica común se compartirán para evitar duplicaciones.

Tecnologías

Python: lenguaje principal.

Pydantic 2: definición y validación de los modelos de datos.

uv: gestión del entorno y las dependencias.

DuckDB: almacenamiento y consulta de datos.

Dataverse: integración con sistemas externos.

Reflex: futura interfaz web para consultar y gestionar los albaranes.

Estructura del proyecto

APP_DIS_MAGONSA/
├── src/
│   └── app_dis/
│       ├── __init__.py
│       ├── main.py
│       └── models/
│           ├── __init__.py
│           ├── archivo_original.py
│           ├── datos_extraidos.py
│           ├── albaran.py
│           └── linea_albaran.py
├── tests/
│   └── models/
├── docs/
│   └── architecture.md
├── AGENTS.md
├── README.md
├── pyproject.toml
└── uv.lock

La estructura podrá ampliarse cuando aparezcan nuevas necesidades. No se crearán módulos o capas anticipadamente.

Modelos principales

ArchivoOriginal: representa el PDF recibido y conserva sus metadatos.

DatosExtraidos: conserva la información obtenida del documento antes de su normalización.

Albaran: representa los datos normalizados del albarán.

LineaAlbaran: representa cada residuo y su cantidad dentro del albarán.

Criterios de desarrollo

Priorizar la simplicidad y la legibilidad.

Utilizar las funcionalidades nativas de Python y Pydantic 2.

Evitar abstracciones y capas innecesarias.

Reutilizar la lógica común entre gestores.

Mantener los modelos independientes de la infraestructura.

Añadir estructura únicamente cuando exista una necesidad real.

Documentación

Las decisiones arquitectónicas y los criterios de organización se encuentran en docs/architecture.md.

Las instrucciones para trabajar en el proyecto se encuentran en AGENTS.md.