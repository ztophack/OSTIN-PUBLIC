# Roadmap

Este roadmap expresa prioridades de trabajo, no compromisos de fecha ni promesas de entrega. Cada hito depende de evidencia de implementación, pruebas y revisión; los elementos en ramas privadas no se consideran completados en la versión principal.

## Corto plazo — cerrar la deuda de verificación actual

- Ejecutar en un entorno reproducible las suites nuevas del Intelligence Core sobre el HEAD vigente de la rama de desarrollo y registrar el resultado exacto.
- Resolver la asignación y disponibilidad de CI para ese HEAD; no reutilizar como PASS los resultados de commits anteriores.
- Revisar la migración de persistencia, la integración del Director y el consumo de servicios por los especialistas con pruebas de regresión.
- Completar la decisión de proveedor y el adaptador de autorización humana para revisión de hipótesis, manteniendo el cierre seguro mientras no exista.
- Validar instalación, persistencia, interfaz y recuperación en Windows 11/NTFS del operador.
- Confirmar el estado de las PR de desarrollo y reconciliar sus cambios antes de integrar.

## Medio plazo — integrar capacidades de forma controlada

- Integrar el modelo de entidades, relaciones, temporalidad e hipótesis solo después de superar los criterios de aceptación y CI.
- Completar y validar el contrato de expediente, exportación y comprobaciones de coherencia.
- Ampliar las pruebas de persistencia por especialista y separar con claridad fixtures sintéticos de consultas remotas reales.
- Verificar la disponibilidad y los límites de los conectores institucionales y técnicos en pruebas autorizadas.
- Mejorar la revisión de procedencia, independencia de fuentes y contradicciones sin convertir métricas heurísticas en probabilidades de verdad.

## Largo plazo — ampliar cobertura sin perder trazabilidad

- Evaluar OCR y nuevos formatos documentales mediante corpus, límites de recursos y pruebas reproducibles.
- Ampliar fuentes públicas y relaciones tipadas solo cuando exista procedencia contrastable y un caso de uso legítimo.
- Evolucionar la gestión de conocimiento con controles de calidad y reconstrucción de vistas derivadas.
- Revisar proveedores y adaptadores con criterios de privacidad, seguridad, licencia y compatibilidad.

## Criterio para avanzar

Un hito pasa a completado solo cuando el cambio está identificado por commit, integrado en la rama objetivo, probado en el entorno relevante y acompañado de limitaciones conocidas. El detalle del estado actual está en [project-status.md](project-status.md), [capabilities.md](capabilities.md) y [known-limitations.md](known-limitations.md).
