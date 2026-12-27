# APP_DIS

Aplicación Python para el procesamiento, extracción y normalización de albaranes procedentes de distintos gestores de residuos.

## Objetivo

APP_DIS permite procesar documentos PDF de diferentes gestores y transformar la información que contienen a un modelo de datos común.

El proyecto está diseñado para:

- Recibir y registrar documentos PDF.
- Extraer información de los albaranes.
- Conservar los datos extraídos antes de su normalización.
- Normalizar la información mediante modelos comunes.
- Almacenar y consultar los datos con DuckDB.
- Integrar posteriormente la información con Microsoft Dataverse.
- Proporcionar una interfaz web de consulta y gestión mediante Reflex.

Cada gestor tendrá su propio directorio de entrada y punto de ejecución. La lógica común de procesamiento se compartirá para evitar duplicaciones.

## Tecnologías

| Tecnología | Uso |
|---|---|
| Python | Lenguaje principal |
| Pydantic 2 | Modelado y validación de datos |
| pypdf | Separación de PDFs por páginas |
| uv | Gestión del proyecto y dependencias |
| pytest | Pruebas |
| DuckDB | Almacenamiento y consulta local |
| Reflex | Interfaz web futura |
| Microsoft Dataverse | Integración externa futura |

## Estructura del proyecto

```text
APP_DIS/
├── .agents/
│   └── skills/
├── docs/
│   └── architecture.md
├── src/
│   └── app_dis/
│       ├── __init__.py
│       ├── main.py
│       ├── pdf.py
│       ├── config/
│       │   ├── __init__.py
│       │   ├── paths.py
│       │   └── gestores/
│       │       ├── __init__.py
│       │       └── gestor_a.py
│       └── models/
│           ├── __init__.py
│           ├── archivo_original.py
│           ├── datos_extraidos.py
│           ├── albaran.py
│           └── linea_albaran.py
├── tests/
│   ├── models/
│   │   ├── test_archivo_original.py
│   │   ├── test_datos_extraidos.py
│   │   ├── test_albaran.py
│   │   └── test_linea_albaran.py
│   ├── test_extract_text.py
│   └── test_split_pdf.py
├── AGENTS.md
├── README.md
├── opencode.json
├── skills-lock.json
├── pyproject.toml
└── uv.lock
```

La estructura se ampliará cuando las necesidades de implementación lo justifiquen.

## Modelos principales

Los datos del proyecto se representan mediante cuatro modelos Pydantic:

- **ArchivoOriginal:** metadatos y referencia al PDF original.
- **DatosExtraidos:** información identificada directamente en el documento, antes de normalizarla.
- **Albaran:** datos normalizados del albarán.
- **LineaAlbaran:** residuos y cantidades asociados al albarán.

Los modelos son independientes de las tecnologías de persistencia e integración.

## Instalación

Se necesita Python y [uv](https://docs.astral.sh/uv/).

Desde el directorio raíz del proyecto:

```bash
uv sync
```

## Ejecución

Para ejecutar el punto de entrada principal:

```bash
uv run python -m app_dis.main
```

## Pruebas

Para ejecutar todas las pruebas:

```bash
uv run pytest
```

Para obtener información detallada de cada prueba:

```bash
uv run pytest -v
```

## Documentación del proyecto

- [`docs/architecture.md`](docs/architecture.md): arquitectura, modelos, relaciones, flujo de procesamiento y decisiones técnicas.
- [`AGENTS.md`](AGENTS.md): instrucciones y criterios de desarrollo para los agentes de programación.

## Estado actual

La estructura inicial, la configuración de rutas y gestores, los modelos Pydantic, la separación de PDFs por páginas, la extracción de texto plano de PDFs de una página mediante pypdf y sus pruebas están implementados.

Las siguientes etapas de desarrollo son:

1. Recepción y registro de documentos PDF.
2. Extracción de información.
3. Normalización de albaranes.
4. Persistencia local con DuckDB.
5. Desarrollo de la interfaz con Reflex.
6. Integración con Dataverse.