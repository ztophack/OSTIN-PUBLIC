# Capacidades y estado verificable

Esta tabla distingue la presencia de código en `main`, las ampliaciones que solo están en ramas y las funciones incompletas. “Verificado” se limita a la referencia y prueba indicadas; no equivale a validación de producción. Los SHA identifican snapshots privados de código y no publican su contenido.

| Capacidad | Estado | Evidencia | Notas |
|---|---|---|---|
| Director: planificación, coordinación y verificación final | Parcial | OSTIN `main @ 174f7df5398874c780a94a531ae58e84d3020b6d` | Existe en la versión 0.8.0; persisten límites de cancelación dentro de conectores y validación de interfaz. |
| Director con DAG estático y planificación topológica | Verificado | Implementación `87314f49a6a8dbb10b4c3c4f393d65815fe5dbf0`; validación CI `fa49408124b70b237d4033375105049c900406ee`; presente en `main @ 174f7df5` | Run 41: 5/5 jobs y 72 pruebas en matriz Windows/Ubuntu y Python 3.13/3.15. El grafo no se modifica dinámicamente durante la ejecución. |
| Autorización por tarea y bloqueo de operaciones activas | Parcial | OSTIN `main @ 174f7df5398874c780a94a531ae58e84d3020b6d` | La versión principal documenta aprobación específica de consultas de red y bloqueo de operaciones activas. La cobertura ampliada para grants malformados y escenarios adicionales está en la rama de desarrollo, no en main. |
| Identidad digital (Maigret y Sherlock) | Parcial | OSTIN `main @ 174f7df5`; rama de desarrollo `7e47bef6be054e23af7ee7a9d94824b575bbe365` | Maigret cuenta con runtime separado. Sherlock dispone de adaptación limitada, pero su instalación/preflight y uso real en Windows siguen pendientes. Las pruebas recientes emplean adaptadores simulados. |
| Huella web (RDAP y Certificate Transparency) | Parcial | OSTIN `main @ 174f7df5` | Adaptadores pasivos documentados. No se verificó tráfico real en la batería CI descrita; la integración de SpiderFoot no está realizada. |
| Infraestructura: consultas DNS pasivas | Parcial | OSTIN `main @ 174f7df5` | Se documentan consultas DNS mediante DNS-over-HTTPS. No se realiza escaneo de puertos ni contacto directo con el dominio objetivo. No se verificaron consultas reales en esta sesión. |
| Fuentes institucionales (CISA/NIST, BOE, BOJA y BORME) | Parcial | OSTIN `main @ 174f7df5` | Hay conectores de consulta de solo lectura y límites por fuente. Las pruebas de persistencia más recientes usan adaptadores simulados; disponibilidad y comportamiento remoto real no se verificaron en esta sesión. |
| Biblioteca local MITRE ATT&CK STIX | Parcial | OSTIN `main @ 174f7df5` | Existe importador local y búsqueda offline descritos. Las pruebas son sintéticas; la importación de una distribución oficial completa en el equipo del operador no está verificada. |
| Organizaciones y menciones BORME | Parcial | OSTIN `main @ 174f7df5` | La búsqueda de sumarios detecta menciones textuales; no certifica inscripción, vigencia, administradores ni titularidad. |
| Extracción y búsqueda documental PDF, DOCX y texto | Parcial | OSTIN `main @ 174f7df5` | Extracción local con localizadores e índices por expediente. OCR, formatos adicionales y validación con corpus real del operador no están completados. |
| Verificación, procedencia, discrepancias y grafo de evidencias | Parcial | OSTIN `main @ 174f7df5` | Analiza observaciones guardadas y relaciones explícitas admitidas. La convergencia no demuestra independencia y no se calcula una probabilidad de verdad. |
| Persistencia de expedientes, observaciones y artefactos en SQLite | Parcial | OSTIN `main @ 174f7df5` | La persistencia local existe; la consistencia integral y el comportamiento en el entorno Windows del operador requieren validación adicional. |
| Intelligence Core: entidades, relaciones, temporalidad e hipótesis | En rama, no mergeado | Rama `feat/intelligence-core-2026-12-07 @ 7e47bef6be054e23af7ee7a9d94824b575bbe365`; servicios `e3519cf3412c05392eaa44fb44b2d8d580fcc314` | El cambio de árbol está en una rama que compara 200 commits por delante de main. No es una capacidad integrada en la versión principal. La ejecución de las pruebas de esta rama sobre el HEAD actual no está verificada. |
| Conexión del Director con servicios de Intelligence Core | En rama, no mergeado | `971bb23e9e5fe14ec83000a8b2c3674af12ccf73`; snapshot actual `7e47bef6be054e23af7ee7a9d94824b575bbe365` | El Director acepta el conjunto tipado de servicios y observaciones con sugerencias de entidad. No está integrado en main. |
| Evaluación de hipótesis y solicitudes de revisión | En rama, no mergeado | `3690dd2f6bfc87d2224d8b13c93baceeea684e5c`; `2e4ded6475037db6370a5adf723c38e4dc80f486` | La evaluación no confirma automáticamente la hipótesis. Sin autorizador humano real, la confirmación falla cerrada y la solicitud queda pendiente de revisión. |
| Autorizador humano real de revisión de hipótesis | No implementado | Rama de desarrollo `7e47bef6be054e23af7ee7a9d94824b575bbe365` | Existe un contrato de interfaz; no se verificó un proveedor de identidad/autorización real conectado. Los dobles de prueba no demuestran esa integración. |
| Gestor unificado de proveedores de IA | En rama, no mergeado | Rama `feat/intelligence-core-2026-12-07 @ 7e47bef6be054e23af7ee7a9d94824b575bbe365` | La rama añade componentes de gestión y adaptación de proveedores. No está en main; no se verificó una llamada remota real sobre el HEAD actual. |
| Contrato, exportación y validación semántica de expedientes | En rama, no mergeado | Rama `7e47bef6be054e23af7ee7a9d94824b575bbe365`; PR de desarrollo #15 abierta | Hay pruebas sintéticas de persistencia/exportación en commits anteriores. No prueban la verdad de los datos ni validan el HEAD actual. |
| Interfaz Streamlit y visualización local | Parcial | OSTIN `main @ 174f7df5` | Existen pantallas y flujos para investigación, documentos y verificación. No se verificó una prueba end-to-end en navegador durante esta sesión. |
| Validación local en Windows 11/NTFS del operador | Planificado | Estado de desarrollo actualizado el 2026-12-08; OSTIN `7e47bef6` | Las pruebas en runners Windows no equivalen a probar el equipo y los datos reales del operador. |
| CI para el HEAD actual de Intelligence Core | Parcial | OSTIN `7e47bef6be054e23af7ee7a9d94824b575bbe365` | El árbol incorpora suites y un workflow, pero no se encontró una ejecución de Actions asociada al HEAD actual ni un estado combinado de comprobaciones. Los PASS históricos corresponden a otros commits. |

## Clasificación de cambios posteriores a main

La comparación actual de OSTIN devuelve 200 commits por delante y cero por detrás. La búsqueda de commits disponible en esta conexión solo devolvió una parte del historial; por tanto, no se declara una clasificación individual completa de los 200 commits. La comparación de árboles permite agrupar el cambio visible por áreas:

- **Intelligence Core:** modelado de entidades, relaciones, temporalidad, hipótesis, servicios e integración de verificación. En rama.
- **Agentes y Director:** ampliaciones de contratos, coordinación, verificación y cobertura de permisos. Mezcla de funciones existentes en main y cambios adicionales en rama.
- **SQLite y persistencia:** cambios de esquema y servicios para las capacidades nuevas. En rama.
- **Dossier:** contrato, exportación y validación. En rama y relacionado con PR de desarrollo abierta.
- **Autorización:** ampliación de pruebas y endurecimiento de grants. Parte del bloqueo de operaciones activas ya está en main; el endurecimiento adicional permanece en rama.
- **Proveedores de IA:** gestor y adaptadores unificados. En rama.
- **Pruebas, documentación y CI:** nuevos módulos de pruebas y actualización de documentación/workflows. El código de pruebas está en rama; no se encontró CI del HEAD actual.

## Referencias de estado

- OSTIN `main`: `174f7df5398874c780a94a531ae58e84d3020b6d`.
- OSTIN rama de desarrollo: `7e47bef6be054e23af7ee7a9d94824b575bbe365`.
- Comparación: 200 commits por delante, cero por detrás; ancestro común `174f7df5`.
- PR #15 de desarrollo: abierta al realizar la inspección.
- Versión de fuente declarada en main: 0.8.0. No se verificó una release 0.9.0.

“Verificado” se refiere a evidencia identificada y acotada; “parcial” indica que el componente existe pero quedan dependencias o validaciones relevantes; “en rama, no mergeado” identifica trabajo que no forma parte de main; “planificado” no implica implementación; “no implementado” significa que no se encontró la integración funcional requerida.
