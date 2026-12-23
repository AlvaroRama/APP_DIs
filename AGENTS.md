# Instrucciones para agentes de programación

## 1. Antes de realizar cambios

Antes de modificar el proyecto:

1. Leer `README.md` para comprender el objetivo y el estado general.
2. Leer `docs/architecture.md` para conocer las decisiones arquitectónicas.
3. Revisar el código existente antes de proponer modificaciones.
4. Consultar la documentación oficial cuando se trabaje con una biblioteca o tecnología concreta.

No asumir que una funcionalidad está pendiente si ya existe en el código.

## 2. Principios generales de desarrollo

Priorizar siempre:

- Simplicidad.
- Legibilidad.
- Mantenibilidad.
- Reutilización de la lógica existente.
- Soluciones proporcionales al problema.

Evitar:

- Abstracciones prematuras.
- Capas arquitectónicas innecesarias.
- Clases o funciones que no aporten una responsabilidad clara.
- Duplicación de código.
- Dependencias adicionales sin una justificación concreta.
- Implementar funcionalidades futuras antes de necesitarlas.

No modificar la arquitectura únicamente por preferencias personales o por aplicar patrones de diseño de forma preventiva.

Si existe una solución sencilla que cumple los requisitos, preferirla frente a otra más compleja.

## 3. Arquitectura del proyecto

Las decisiones arquitectónicas están documentadas en `docs/architecture.md`.

Respetar especialmente los siguientes criterios:

- Utilizar un único paquete Python principal: `app_dis`.
- Mantener los modelos de dominio independientes de DuckDB, Dataverse y Reflex.
- Cada gestor tendrá su propio directorio de entrada y punto de ejecución.
- Los distintos gestores compartirán la lógica común.
- Utilizar configuración para datos estáticos, equivalencias y patrones.
- Utilizar Python para transformaciones y reglas que requieran lógica específica.
- No crear módulos o clases independientes por gestor hasta que las diferencias reales lo justifiquen.
- Tratar cada documento como una unidad independiente de procesamiento.

No introducir repositorios, servicios, factorías, interfaces abstractas o capas adicionales sin explicar primero qué problema concreto resuelven.

## 4. Python y Pydantic

Utilizar Python moderno y Pydantic 2.

La referencia principal para Pydantic será su documentación oficial:

https://pydantic.dev/docs/validation/latest/get-started/

Seguir las recomendaciones y patrones de la documentación oficial.

### Criterios de modelado

- Utilizar `BaseModel` para representar y validar datos externos o datos que necesiten validación.
- Utilizar los tipos estándar de Python siempre que sean suficientes.
- Utilizar `Field` para valores por defecto y restricciones declarativas cuando sean necesarias.
- Preferir las validaciones nativas de Pydantic.
- Utilizar `field_validator` o `model_validator` únicamente cuando las validaciones estándar no resuelvan el requisito.
- Evitar validadores personalizados innecesarios.
- No duplicar validaciones que Pydantic ya realiza.
- No añadir restricciones que no correspondan a una regla real del dominio.
- No configurar opciones de Pydantic de forma preventiva si no existe una necesidad concreta.
- Mantener los modelos independientes de la base de datos y de la interfaz.

Antes de implementar una validación personalizada, comprobar si existe una funcionalidad nativa que resuelva el mismo problema.

Cuando haya dudas sobre el comportamiento de Pydantic, consultar su documentación mediante Context7 o la documentación oficial.

## 5. Gestión de gestores

Cada gestor tendrá su propio punto de entrada.

Sin embargo, la lógica general de recepción, extracción, normalización y procesamiento deberá reutilizarse.

No duplicar el pipeline para cada gestor.

Las diferencias entre gestores se resolverán de forma proporcional a su complejidad:

- Configuración para patrones, equivalencias y datos estáticos.
- Funciones Python para transformaciones específicas.
- Componentes independientes únicamente cuando exista una diferencia funcional que lo justifique.

No anticipar las particularidades de gestores que todavía no se hayan implementado.

## 6. Modelos y datos

Los modelos principales son:

- `ArchivoOriginal`
- `DatosExtraidos`
- `Albaran`
- `LineaAlbaran`

Respetar sus responsabilidades y relaciones definidas en `docs/architecture.md`.

Consideraciones importantes:

- El PDF original se conserva en el sistema de archivos.
- `ArchivoOriginal` representa sus metadatos y ubicación.
- `DatosExtraidos` conserva los datos identificados antes de normalizarlos.
- No almacenar el texto completo extraído del PDF en `DatosExtraidos`.
- `Albaran` representa los datos normalizados.
- `LineaAlbaran` representa cada residuo y su cantidad.
- Un albarán puede tener varias líneas.

No mezclar datos extraídos y datos normalizados ni hacer que un modelo asuma responsabilidades de otro.

## 7. Persistencia e integración

DuckDB será el almacenamiento local principal de los datos estructurados.

Los modelos Pydantic no deben depender de DuckDB.

No implementar una capa de abstracción de persistencia mientras no exista una necesidad real.

Dataverse será un destino de integración externo y no debe condicionar los modelos de dominio.

No implementar la integración con Dataverse antes de disponer de un flujo local de procesamiento y persistencia estable.

## 8. Pruebas

Utilizar pytest.

Cuando se modifique o añada funcionalidad:

1. Crear o actualizar las pruebas correspondientes.
2. Cubrir el comportamiento esperado y los casos relevantes.
3. Evitar pruebas redundantes o que solo reproduzcan detalles internos de implementación.
4. Ejecutar las pruebas después de los cambios.

Comando principal:

```bash
uv run pytest
```

Para obtener más detalle:

```bash
uv run pytest -v
```

No dar por finalizada una modificación si las pruebas correspondientes fallan.

## 9. Dependencias y herramientas

Utilizar `uv` para gestionar las dependencias del proyecto.

Antes de añadir una dependencia:

1. Comprobar si Python o alguna dependencia existente ya resuelve el problema.
2. Valorar si la nueva dependencia aporta una ventaja real.
3. Explicar por qué es necesaria.

No añadir bibliotecas por comodidad si existe una solución sencilla con las herramientas actuales.

## 10. Documentación

Mantener actualizados:

- `README.md`: descripción, tecnologías, estructura y comandos básicos.
- `docs/architecture.md`: arquitectura, responsabilidades, relaciones y decisiones técnicas.

No duplicar innecesariamente contenido entre ambos documentos.

Si se modifica una decisión arquitectónica, actualizar primero la documentación correspondiente y después el código.

## 11. Forma de trabajar

Antes de realizar cambios que afecten a la arquitectura o al diseño de los modelos:

1. Explicar brevemente el problema.
2. Presentar la solución propuesta.
3. Justificar por qué es la alternativa más sencilla y adecuada.
4. Esperar confirmación cuando el cambio implique una decisión arquitectónica no acordada.

Para modificaciones pequeñas que respeten las decisiones existentes, se puede proceder directamente.

No realizar refactorizaciones generales que no estén relacionadas con la tarea solicitada.

No cambiar nombres, estructuras o responsabilidades de elementos existentes sin una razón concreta.

## 12. Funcionalidades futuras

No implementar anticipadamente:

- OCR.
- Persistencia con DuckDB.
- Integración con Dataverse.
- Interfaz con Reflex.
- Colas de tareas.
- Arquitecturas de procesamiento asíncrono.
- Sistemas complejos de configuración por gestor.

Estas funcionalidades se incorporarán cuando corresponda dentro de la evolución del proyecto.

La prioridad es construir primero un flujo de procesamiento sencillo, funcional y probado para un documento real.