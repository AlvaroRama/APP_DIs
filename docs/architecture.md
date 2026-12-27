# Arquitectura del proyecto

## 1. Objetivo

APP_DIS es una aplicación Python destinada al procesamiento y normalización de albaranes recibidos de distintos gestores de residuos.

El sistema tiene como objetivos:

1. Recibir documentos PDF.
2. Registrar los archivos originales y sus metadatos.
3. Extraer la información de los documentos.
4. Conservar los datos extraídos antes de su normalización.
5. Normalizar la información mediante un modelo común.
6. Almacenar y consultar los datos mediante DuckDB.
7. Integrar posteriormente la información con Dataverse.
8. Permitir la consulta y gestión de los documentos mediante una interfaz web con Reflex.

La arquitectura debe permitir incorporar nuevos gestores sin duplicar la lógica común.

## 2. Principios de diseño

- Priorizar la simplicidad y la legibilidad.
- Separar responsabilidades cuando aporte una ventaja real.
- Reutilizar la lógica común.
- Mantener los modelos independientes de la infraestructura.
- No anticipar necesidades futuras mediante módulos o capas innecesarias.
- Utilizar las funcionalidades nativas de Python y Pydantic 2 siempre que sea posible.
- Mantener una arquitectura que pueda evolucionar sin introducir complejidad prematura.

## 3. Organización del proyecto

El proyecto utiliza una estructura `src` y un único paquete Python principal: `app_dis`.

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

Esta es la estructura inicial. Se ampliará únicamente cuando las necesidades del proyecto lo justifiquen.

No es necesario separar el código en múltiples paquetes Python ni introducir capas arquitectónicas adicionales.

## 4. Gestión de gestores

Cada gestor tendrá su propio directorio de entrada de documentos y un punto de ejecución específico.

El sistema conocerá el gestor desde el punto de entrada que inicia el procesamiento. No será necesario analizar previamente el PDF para identificar a qué gestor pertenece.

Los distintos puntos de entrada deberán reutilizar la misma lógica común, evitando duplicaciones.

### Particularidades de los gestores

Se utilizará un enfoque mixto:

- **Configuración:** para datos estáticos, equivalencias, patrones y parámetros.
- **Python:** para transformaciones y reglas que requieran lógica específica.

No se crearán módulos, clases o extractores independientes para cada gestor hasta que las diferencias reales entre documentos lo justifiquen.

La configuración se organiza en `src/app_dis/config/`: `paths.py` centraliza las rutas base y `config/gestores/` contiene los detalles estáticos de cada gestor.

## 5. Modelos de datos

Los modelos principales se implementan con Pydantic 2.

### 5.1. ArchivoOriginal

Representa el PDF original recibido.

Conserva:

- Identificador único.
- Gestor de procedencia.
- Nombre original del fichero.
- Ruta de almacenamiento.
- Hash SHA-256.
- Tamaño del fichero.

El modelo representa los metadatos del archivo, no su contenido binario. El PDF se conserva en el sistema de archivos.

### 5.2. DatosExtraidos

Representa la información identificada directamente en el PDF, antes de su normalización.

Conserva:

- Identificador único.
- Referencia al archivo original.
- Diccionario con los datos extraídos.
- Fecha de extracción.

Los datos deben conservar su representación original siempre que sea posible.

No se almacena el texto completo extraído del PDF. Cuando sea necesario consultar el contenido textual, podrá volver a obtenerse a partir del documento original mediante un proceso de extracción.

La información extraída no debe sustituirse por los valores normalizados posteriormente.

### 5.3. Albaran

Representa la información normalizada del documento.

Conserva:

- Identificador único.
- Referencia al archivo original.
- Referencia a los datos extraídos.
- Gestor.
- Número de albarán.
- Documento de identificación.
- Fecha de envío.
- Nombre del productor.
- NIMA del productor.

Los campos que no estén presentes en determinados documentos podrán ser opcionales.

### 5.4. LineaAlbaran

Representa cada residuo incluido en el albarán.

Conserva:

- Identificador único.
- Referencia al albarán.
- Nombre del residuo.
- Cantidad.
- Unidad de medida.

Un albarán tendrá una o más líneas. Lo habitual será una línea, aunque algunos gestores pueden incluir varios residuos en el mismo documento.

No se impondrá un límite máximo artificial de líneas.

## 6. Relaciones entre modelos

Las relaciones se representan mediante identificadores UUID.

```text
                 ArchivoOriginal
                  /           \
                 /             \
        DatosExtraidos         Albaran
                                  |
                                  |
                            LineaAlbaran
                            (una o varias)
```

Relaciones:

- `DatosExtraidos.archivo_original_id` → `ArchivoOriginal.id`
- `Albaran.archivo_original_id` → `ArchivoOriginal.id`
- `Albaran.datos_extraidos_id` → `DatosExtraidos.id`
- `LineaAlbaran.albaran_id` → `Albaran.id`

Cada archivo original representa un único PDF y, según el diseño actual, corresponde a un único albarán.

Pydantic valida los tipos de los identificadores, pero no comprueba por sí mismo la existencia de los registros relacionados.

La regla de que cada albarán debe tener una o más líneas se garantizará en la lógica de procesamiento y persistencia, no mediante validaciones adicionales en los modelos Pydantic.

La integridad de las relaciones también se garantizará en la persistencia.

## 7. Flujo de procesamiento

El procesamiento se organizará de manera que cada documento pueda tratarse de forma independiente.

El flujo previsto es:

```text
PDF recibido
     |
     v
ArchivoOriginal
     |
     v
Lectura y extracción del PDF
     |
     v
DatosExtraidos
     |
     v
Normalización
     |
     +------> Albaran
     |           |
     |           +------> LineaAlbaran
     |
     v
Persistencia en DuckDB
```

Las responsabilidades se distribuyen de la siguiente manera:

- **ArchivoOriginal:** representa el documento recibido y sus metadatos.
- **Extracción:** obtiene los datos originales identificados en el documento.
- **DatosExtraidos:** conserva el resultado de la extracción sin normalizar.
- **Normalización:** transforma los datos extraídos al modelo común.
- **Albaran y LineaAlbaran:** representan la información normalizada.
- **DuckDB:** almacena los datos estructurados para su consulta.

Los modelos Pydantic representan y validan los datos. No son responsables de leer PDFs, extraer información, normalizar documentos ni guardar información en la base de datos.

## 8. Conservación de la información original

Se conservarán los datos originales extraídos del PDF independientemente de las transformaciones y normalizaciones posteriores.

La información normalizada no sustituirá a los datos originales.

Esta separación permitirá:

- Revisar errores de extracción.
- Modificar las reglas de normalización.
- Volver a procesar documentos.
- Comparar los datos extraídos con los normalizados.

El PDF original también se conservará como documento de referencia en el sistema de archivos.

No se almacenará inicialmente una copia del texto completo extraído. Si es necesario consultarlo, podrá volver a extraerse del PDF original.

## 9. Persistencia y almacenamiento

### 9.1. Sistema de archivos

Los documentos PDF originales se conservarán en el sistema de archivos.

`ArchivoOriginal` almacenará la ruta y los metadatos necesarios para localizar e identificar cada documento.

La organización concreta de los directorios se definirá al implementar la recepción y el almacenamiento de los documentos.

### 9.2. DuckDB

DuckDB será el almacenamiento local principal para los datos estructurados y su consulta.

Se almacenarán los registros correspondientes a los cuatro modelos:

- `ArchivoOriginal`
- `DatosExtraidos`
- `Albaran`
- `LineaAlbaran`

El contenido binario de los PDF no se almacenará en DuckDB.

Se utilizará directamente desde el código que necesite interactuar con la base de datos, sin introducir inicialmente una capa de abstracción.

Los modelos de dominio no dependerán de DuckDB.

### 9.3. Dataverse

Dataverse será un destino de integración externo.

No se utilizará como base de datos principal de trabajo ni condicionará el diseño de los modelos de dominio.

La integración se desarrollará cuando el procesamiento y la persistencia local estén establecidos.

## 10. Extracción de documentos

Los documentos recibidos podrán contener texto nativo o ser documentos escaneados.

La solución deberá contemplar ambas situaciones:

- Extracción de información de PDFs con capa de texto.
- OCR para documentos escaneados.

Inicialmente se trabajará con los formatos de albarán conocidos.

La extracción de texto de PDFs con capa de texto se realiza con `pypdf` en modo `layout`, para conservar la disposición de las columnas y facilitar la posterior extracción de campos con expresiones regulares.

La función `extract_text` solo admite documentos de una página. Si recibe un PDF con varias páginas, lanza `MultiPagePdfError`; esos documentos deben dividirse previamente con `split_pdf`.

La elección de la biblioteca de OCR y de la estrategia de extracción de campos se realizará cuando se implementen estas funcionalidades, valorando las necesidades reales de los documentos.

La extracción deberá permitir conservar los campos originales identificados antes de su normalización.

## 11. Interfaz web

Se contempla desarrollar una interfaz web utilizando Reflex.

La interfaz utilizará los mismos modelos y la lógica de procesamiento de la aplicación.

No se duplicará la lógica de negocio en la interfaz.

La implementación de la interfaz se abordará cuando estén desarrolladas las funcionalidades principales de procesamiento y persistencia.

## 12. Pruebas

Se utilizará pytest para comprobar el comportamiento de los modelos y las funcionalidades principales.

Las pruebas se desarrollarán progresivamente junto con cada funcionalidad.

Se priorizarán pruebas sencillas, centradas en el comportamiento esperado y en los casos relevantes del procesamiento.

## 13. Estado de implementación

La siguiente tabla distingue entre las funcionalidades implementadas y las decisiones o trabajos pendientes.

| Funcionalidad | Estado |
|---|---|
| Estructura inicial del paquete | Implementada |
| Modelos Pydantic | Implementados |
| Tests de los modelos | Implementados |
| Estructura de configuración de rutas y gestores | Implementada |
| Separación de PDFs por páginas | Implementada |
| Extracción de texto plano de PDFs de una página | Implementada |
| Recepción y registro de PDFs | Pendiente |
| Extracción de información | Pendiente |
| OCR | Pendiente |
| Normalización de albaranes | Pendiente |
| Conservación de PDF originales en el sistema de archivos | Decidida, pendiente de implementación |
| Persistencia con DuckDB | Decidida, pendiente de implementación |
| Integración con Dataverse | Futura |
| Interfaz con Reflex | Futura |
| Procesamiento mediante colas de tareas | No previsto inicialmente |

## 14. Decisiones pendientes

Las siguientes decisiones se tomarán cuando exista una necesidad concreta:

- Biblioteca de OCR y estrategia de extracción de campos.
- Contenido concreto de la configuración de cada gestor (patrones, equivalencias y parámetros).
- Diseño de las tablas de DuckDB.
- Organización concreta de los directorios de archivos originales.
- Gestión de errores y reintentos del procesamiento.
- Integración con Dataverse.
- Diseño e implementación de la interfaz Reflex.
- Necesidad de incorporar una cola de tareas para procesamiento asíncrono.

No se crearán estructuras para estas funcionalidades hasta que se empiecen a implementar y exista una justificación concreta.