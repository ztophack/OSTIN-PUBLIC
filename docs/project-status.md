# Estado público del proyecto

**Fecha de revisión:** 2026-12-08  
**Versión de fuente declarada en OSTIN main:** 0.8.0  
**Estado de la plataforma:** desarrollo activo; no se verificó una release 0.9.0.

## Referencias de código

| Referencia | HEAD | Interpretación |
|---|---|---|
| OSTIN `main` | `174f7df5398874c780a94a531ae58e84d3020b6d` | Base principal consultada; declara versión de fuente 0.8.0. |
| OSTIN `feat/intelligence-core-2026-12-07` | `7e47bef6be054e23af7ee7a9d94824b575bbe365` | Rama de desarrollo; no integrada en main. |
| OSTIN-MEMORY `docs/intelligence-core-sync-2026-12-08` | `23e32546bb4994eaa2b75b9405d3d809acbb3f15` | Referencia de memoria técnica de desarrollo, separada del runtime de OSTIN. |

La comparación de OSTIN indica 200 commits por delante y cero por detrás respecto de main. La búsqueda disponible no devolvió el historial completo: los cambios se agruparon por áreas, sin afirmar una clasificación individual de cada commit.

## Capacidades verificadas en main

- Director con coordinación de tareas, concurrencia acotada y fase final de verificación.
- DAG estático de dependencias del Director, con validación y pruebas CI registradas.
- Persistencia local de expedientes, ejecuciones, eventos, observaciones y referencias a artefactos.
- Siete especialistas registrados alrededor del Director, todos con implementación parcial.
- Consultas pasivas y conectores documentados para fuentes públicas, sujetas a autorización y límites.
- Extracción local de documentos y análisis de procedencia, discrepancias y grafo de evidencia.

La matriz [capabilities.md](capabilities.md) identifica la evidencia y las limitaciones de cada elemento. El estado de agentes declarado en la fuente es **0/8 roles completos**.

## Componentes en desarrollo, fuera de main

- Modelo ampliado de entidades, relaciones, temporalidad e hipótesis.
- Integración de los servicios de inteligencia con el Director y el verificador.
- Gestor unificado de proveedores y sus adaptadores.
- Contrato, exportación y validación ampliada de expedientes.
- Endurecimiento adicional de pruebas de autorización y regresión.

Estos cambios se encuentran en la rama de desarrollo y en PR de desarrollo aún no integradas. Su presencia en una rama no equivale a release ni a aceptación en main.

## Componentes planificados o pendientes

- Adaptador real de autorización humana para confirmar hipótesis.
- Ejecución de las suites de Intelligence Core sobre el HEAD actual.
- Validación local en Windows 11/NTFS y prueba end-to-end de Streamlit en navegador.
- Verificación autorizada de conectores frente a fuentes remotas reales.
- OCR y mayor cobertura de formatos documentales.
- Clasificación completa del historial de commits de desarrollo.

## Validación y bloqueos

Hay ejecuciones CI históricas satisfactorias para commits anteriores, incluida la validación del DAG. Sin embargo, no se localizó una ejecución de Actions ni un estado combinado de comprobaciones para el HEAD actual de la rama de Intelligence Core. No se deben trasladar resultados antiguos a ese commit. El repositorio de desarrollo registra además problemas de disponibilidad de runners/CI; la causa de facturación comunicada no fue verificada independientemente en esta sesión.

No se ejecutaron pruebas funcionales de OSTIN desde este ciclo documental. Tampoco se realizaron consultas OSINT reales ni pruebas en el equipo Windows del operador.

## Próximos hitos

1. Ejecutar y registrar la suite del HEAD actual.
2. Cerrar el autorizador humano y probar los límites de revisión.
3. Completar validación Windows local y UI.
4. Reconciliar y revisar las PR de desarrollo antes de integrar.
5. Actualizar este documento solo cuando cambie la evidencia de la rama principal o exista una nueva referencia validada.

Este estado es una fotografía documental de los commits indicados, no una garantía de funcionamiento en producción.
