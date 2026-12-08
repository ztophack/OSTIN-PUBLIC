# Gestión del conocimiento

OSTIN organiza la información de una investigación alrededor de expedientes locales. Los resultados de las tareas no deberían quedar como mensajes aislados: se conservan como observaciones estructuradas, asociadas a su ejecución y a la procedencia disponible. Los artefactos originales se mantienen diferenciados de las representaciones normalizadas y de las vistas derivadas.

## Captura y organización

Una investigación puede combinar consultas técnicas autorizadas con documentos aportados por el operador. Los resultados se vinculan al expediente correspondiente. Para cada observación interesa mantener, cuando se dispone de esos datos, la fuente, el tipo de dato, el momento, el agente o tarea que la generó, sus limitaciones y la referencia al artefacto. Los documentos extraídos conservan localizadores que permiten volver al pasaje, página, párrafo o fila de origen.

La persistencia local utiliza una base de datos relacional. El índice documental permite buscar dentro del expediente elegido; los hashes ayudan a detectar cambios y duplicaciones de archivos o fragmentos. Los límites de tamaño y volumen reducen el riesgo de crecimiento descontrolado. La extracción no convierte automáticamente un fragmento en una cita certificada: el original debe revisarse cuando la conclusión dependa de él.

## Relaciones y grafo de evidencia

La capa de verificación puede organizar las observaciones y sus fuentes como un grafo conceptual. El sujeto observado se relaciona con las observaciones y los orígenes que las proporcionaron. Solo se representan relaciones tipadas cuando existe una base explícita suficiente, como determinados registros técnicos. Las coincidencias de nombres, alias o menciones societarias no deben generar automáticamente vínculos de identidad.

Las evaluaciones y el grafo son vistas derivadas: pueden reconstruirse a partir de la información conservada y no deben sobrescribir los registros originales. Esta separación permite corregir una interpretación sin borrar el historial de lo que se observó.

## Trazabilidad y límites

La procedencia debe permitir responder: qué se observó, en qué investigación, a partir de qué fuente, mediante qué tarea y con qué limitaciones. La integridad criptográfica de un archivo indica si sus bytes cambiaron respecto del hash registrado; no demuestra que su contenido sea verdadero ni que proceda de una fuente auténtica.

En la versión principal existen persistencia, extracción local, hashes y análisis de evidencia en estado parcial. El modelo ampliado de entidades, relaciones e hipótesis pertenece a la rama no integrada de Intelligence Core. No se ha verificado un mecanismo de aprendizaje automático continuo que modifique por sí mismo el conocimiento de la aplicación. La incorporación de datos y la revisión de conclusiones deben seguir siendo procesos trazables.

Consulta [Modelo de inteligencia](intelligence-model.md) para la diferencia entre observación, entidad, relación e hipótesis, y [Capacidades](capabilities.md) para el estado de cada subsistema.
