# Instrucciones del proyecto

## Antes de realizar cambios

1. Consulta `README.md` para conocer el objetivo y la estructura del proyecto.
2. Consulta `docs/architecture.md` para conocer las decisiones arquitectónicas.
3. Respeta las decisiones y los criterios establecidos en ambos documentos.
4. Si una modificación implica cambiar alguna decisión arquitectónica, explica primero el motivo y sus consecuencias.

## Criterios generales de desarrollo

- Priorizar siempre la simplicidad y la legibilidad.
- Evitar abstracciones, clases, módulos y capas innecesarias.
- No crear estructuras anticipadamente sin una necesidad real.
- Preferir funciones sencillas cuando sean suficientes.
- Reutilizar la lógica común entre gestores.
- No duplicar código para resolver particularidades que puedan tratarse mediante configuración o pequeñas funciones específicas.
- No introducir dependencias sin justificar su necesidad.

## Python y Pydantic

- Utilizar Python y Pydantic 2.
- Seguir las recomendaciones de la documentación oficial de Pydantic 2: https://pydantic.dev/docs/validation/latest/get-started/
- Priorizar las funcionalidades nativas de Pydantic.
- Evitar validadores personalizados cuando la validación estándar sea suficiente.
- No añadir configuraciones o restricciones innecesarias.
- Mantener los modelos de datos sencillos y centrados en representar la información del dominio.

## Organización del código

- Mantener un único paquete principal: `app_dis`.
- Utilizar la estructura `src/`.
- Mantener los modelos de dominio independientes de DuckDB, Dataverse y Reflex.
- No crear capas de repositorios, adaptadores, interfaces o servicios hasta que exista una necesidad concreta.
- No crear módulos vacíos ni estructuras futuras por anticipado.

## Gestión de gestores

- Cada gestor tendrá su propio directorio de entrada.
- El gestor se conocerá desde el punto de entrada que inicia el procesamiento.
- No implementar detección automática del gestor mediante el análisis del PDF.
- Compartir el procesamiento común.
- Utilizar configuración para datos estáticos y particularidades sencillas.
- Utilizar código Python cuando una particularidad requiera lógica específica.

## Pruebas

- Utilizar pytest.
- Crear pruebas para los modelos y las funcionalidades relevantes.
- Priorizar pruebas sencillas que comprueben el comportamiento esperado.
- No introducir complejidad innecesaria en los tests.

## Criterio ante decisiones no documentadas

Si una decisión no está documentada:

1. Proponer primero la solución más sencilla.
2. Explicar brevemente por qué es adecuada.
3. Evitar introducir complejidad sin una justificación concreta.

No modificar decisiones arquitectónicas establecidas sin explicar previamente el motivo.