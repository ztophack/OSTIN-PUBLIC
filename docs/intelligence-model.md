# Modelo de inteligencia

El modelo de inteligencia separa los datos observados de las interpretaciones que se construyen sobre ellos. Esta separación es esencial para que una coincidencia, una relación candidata o una hipótesis no se conviertan en un hecho por el simple procesamiento del sistema.

## Conceptos

- **Observación:** resultado registrado de una tarea. Describe qué devolvió una fuente o un proceso, cuándo se obtuvo y bajo qué limitaciones. Mantiene una referencia a su procedencia y, cuando existe, al artefacto original.
- **Entidad:** representación de un sujeto identificable dentro de una investigación, por ejemplo una organización, un dominio o una cuenta pública. Los nombres alternativos y atributos sirven para organizar información; no prueban que dos referencias correspondan a la misma persona u organización.
- **Relación:** vínculo tipado entre entidades. Debe estar respaldado por observaciones que permitan explicar por qué se propone. Una relación observada en DNS o en un certificado no demuestra propiedad, control, identidad ni autoría.
- **Evidencia:** observación o artefacto relevante para examinar una afirmación. Su utilidad depende de la fuente, el contexto, la fecha, la integridad y las limitaciones. La etiqueta de una fuente no sustituye la revisión de su contenido.
- **Hipótesis:** afirmación que se somete a evaluación. Puede recibir evidencia que la apoye, la contradiga o no permita decidir. Sigue siendo una hipótesis hasta que se complete la revisión correspondiente.

## Evaluación y revisión humana

La rama de Intelligence Core incorpora servicios para entidades, relaciones, temporalidad e hipótesis. También conecta el servicio de hipótesis con el análisis de verificación. La evaluación puede producir un resultado como propuesta, apoyo, refutación o inconclusión y preparar una solicitud de revisión. Esos resultados expresan el estado del análisis; no son una medida calibrada de probabilidad ni una certificación de verdad.

En el estado de código inspeccionado, la evaluación no cambia por sí sola el estado persistido de la hipótesis a confirmada. La solicitud queda pendiente de revisión. La confirmación exige una autorización humana trazable y un autorizador real conectado. Ese adaptador de identidad/autorización no está implementado ni verificado; sin él, la confirmación falla cerrada.

Los commits de integración del servicio y de consumo por el verificador son `e3519cf3412c05392eaa44fb44b2d8d580fcc314` y `3690dd2f6bfc87d2224d8b13c93baceeea684e5c`. Ambos pertenecen a la rama privada de desarrollo, no a `main`. Las pruebas asociadas están presentes en el árbol, pero no se ejecutaron sobre el HEAD actual `7e47bef6` en la sesión de referencia.

La versión principal conserva análisis de procedencia, duplicados, convergencias, discrepancias acotadas y un grafo de relaciones explícitas. La convergencia entre varios hosts no demuestra independencia: pueden replicar una misma fuente. OSTIN no debe inferir identidad por coincidencias nominales ni presentar la evaluación automática como confirmación.
