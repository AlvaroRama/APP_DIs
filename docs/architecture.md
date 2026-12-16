# Arquitectura del proyecto

## 1. Objetivo

`APP_DIS_MAGONSA` es una aplicación Python destinada al procesamiento y normalización de albaranes recibidos de distintos gestores de residuos.

El sistema debe permitir:

1. Recibir documentos PDF.
2. Extraer la información de los documentos.
3. Conservar los datos originales extraídos.
4. Normalizar la información en un modelo común.
5. Almacenar y consultar los datos mediante DuckDB.
6. Integrar posteriormente la información con Dataverse.
7. Permitir la consulta y gestión de los documentos mediante una interfaz web con Reflex.

La arquitectura debe ser sencilla y permitir incorporar nuevos gestores sin duplicar la lógica común.

## 2. Principios de diseño

- Simplicidad antes que abstracciones.
- Separación de responsabilidades cuando aporte una ventaja real.
- Reutilización de la lógica común.
- Independencia de los modelos respecto a la infraestructura.
- No anticipar necesidades futuras mediante módulos o capas innecesarias.
- Utilizar las funcionalidades nativas de Python y Pydantic 2 siempre que sea posible.

## 3. Organización del proyecto

El proyecto utiliza una estructura `src` y un único paquete Python principal: `app_dis`.

```text
APP_DIS/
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
├── docs/
├── AGENTS.md
├── README.md
├── pyproject.toml
└── uv.lock
```

Esta es la estructura inicial. Se ampliará únicamente cuando las necesidades del proyecto lo justifiquen.

No es necesario separar el código en múltiples paquetes Python ni introducir capas arquitectónicas adicionales.

## 4. Gestión de gestores

Cada gestor tendrá su propio directorio de entrada de documentos.

El sistema conocerá el gestor desde el punto de entrada que inicia el procesamiento. No será necesario analizar previamente el PDF para identificar a qué gestor pertenece.

Se contempla disponer de un punto de ejecución independiente para cada gestor, reutilizando la misma lógica común.

### Particularidades de los gestores

Se utilizará un enfoque mixto:

- **Configuración:** para datos estáticos, equivalencias, patrones y parámetros.
- **Python:** para transformaciones y reglas que requieran lógica específica.

No se crearán módulos, clases o extractores independientes para cada gestor hasta que las diferencias reales entre documentos lo justifiquen.

## 5. Modelos de datos

Los modelos principales se implementan con Pydantic 2.

### ArchivoOriginal

Representa el PDF original recibido.

Conserva:

- Identificador único.
- Gestor de procedencia.
- Nombre original del fichero.
- Ruta de almacenamiento.
- Hash SHA-256.
- Tamaño del fichero.
- Fecha de recepción.

### DatosExtraidos

Representa la información obtenida directamente del PDF, antes de su normalización.

Conserva:

- Identificador único.
- Referencia al archivo original.
- Diccionario con los datos extraídos.
- Texto completo extraído, si se decide conservarlo.
- Fecha de extracción.

Los datos deben conservar su representación original siempre que sea posible.

### Albaran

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

### LineaAlbaran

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
    │
    ├── DatosExtraidos
    │
    └── Albaran
           │
           └── LineaAlbaran (una o varias)
```

Relaciones:

- `DatosExtraidos.archivo_original_id` → `ArchivoOriginal.id`
- `Albaran.archivo_original_id` → `ArchivoOriginal.id`
- `Albaran.datos_extraidos_id` → `DatosExtraidos.id`
- `LineaAlbaran.albaran_id` → `Albaran.id`

Cada archivo original representa un único PDF y, según el diseño actual, corresponde a un único albarán.

Pydantic valida los tipos de los identificadores. La integridad de las relaciones se garantizará posteriormente en la persistencia.

## 7. Conservación de la información original

Se conservarán los datos originales extraídos del PDF independientemente de las transformaciones y normalizaciones posteriores.

La información normalizada no sustituirá a los datos originales.

Esta separación permitirá revisar errores de extracción, modificar reglas de normalización y volver a procesar documentos sin perder la información de partida.

## 8. Persistencia y almacenamiento

### DuckDB

DuckDB será el almacenamiento local principal para los datos estructurados y su consulta.

Se utilizará directamente desde la lógica que lo necesite, sin introducir inicialmente una capa de abstracción para bases de datos.

### Dataverse

Dataverse será un destino de integración externo.

No se utilizará como base de datos principal de trabajo ni condicionará el diseño de los modelos de dominio.

## 9. Extracción de documentos

Los documentos recibidos podrán contener texto nativo o ser documentos escaneados.

La solución de extracción deberá contemplar ambas situaciones.

Inicialmente se trabajará con los formatos de albarán conocidos. La incorporación de nuevos gestores deberá aprovechar la lógica común siempre que sea posible.

La elección e implementación de las herramientas de extracción y OCR se abordará cuando se trabaje en esa funcionalidad.

## 10. Interfaz web

Se contempla desarrollar una interfaz web utilizando Reflex.

La interfaz utilizará los mismos modelos y la lógica de procesamiento de la aplicación.

No se duplicará la lógica de negocio en la interfaz.

## 11. Pruebas

Se utilizará pytest para comprobar el comportamiento de los modelos y de las funcionalidades principales.

Las pruebas se desarrollarán progresivamente junto con cada funcionalidad.

## 12. Decisiones pendientes

Las siguientes decisiones se tomarán cuando exista una necesidad concreta:

- Herramientas y estrategia definitiva de extracción PDF y OCR.
- Organización de la configuración específica de cada gestor.
- Diseño de las tablas de DuckDB.
- Estrategia de almacenamiento de los PDF originales.
- Integración con Dataverse.
- Diseño e implementación de la interfaz Reflex.

No se crearán estructuras para estas funcionalidades hasta que se empiecen a implementar.