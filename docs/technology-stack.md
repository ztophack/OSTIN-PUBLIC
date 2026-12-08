# Tecnologías y componentes

La pila de OSTIN combina una aplicación local, persistencia relacional, adaptadores de investigación y herramientas de extracción documental. Esta página describe familias tecnológicas y su función; no publica configuraciones de instalación ni fija versiones de dependencias.

| Área | Tecnología o familia | Uso documentado | Estado y límites |
|---|---|---|---|
| Lenguaje | Python | Lógica de aplicación, coordinación, conectores y procesamiento | Base de implementación de la versión principal. |
| Interfaz | Streamlit | Interfaz local para investigaciones, planificación, revisión y consulta de resultados | Existe en main; la validación end-to-end en navegador Windows no está verificada. |
| Persistencia | SQLite | Expedientes, ejecuciones, eventos, observaciones, artefactos referenciados e índices locales | Presente en main; la validación completa en el equipo del operador sigue pendiente. |
| Orquestación | Director y planificador de dependencias | Construcción del plan, despacho acotado y fase de verificación | El DAG está implementado y validado en main para los casos cubiertos por CI. |
| Identidad digital | Adaptadores Maigret y Sherlock | Consultas delimitadas de perfiles/cuentas públicas | Estado parcial; la disponibilidad de los runtimes y las consultas reales deben comprobarse por separado. |
| Huella web | RDAP y Certificate Transparency | Datos públicos de registro de dominios y certificados | Adaptadores documentados; integración adicional de otras plataformas está pendiente. |
| Infraestructura | DNS sobre HTTPS | Consultas DNS pasivas de tipos admitidos | No es escaneo de puertos ni contacto directo con el dominio objetivo. |
| Fuentes institucionales | CISA/NIST, BOE, BOJA y BORME | Consulta de avisos, legislación, boletines y sumarios publicados | Conectores parciales; las pruebas sintéticas no certifican disponibilidad remota actual. |
| Inteligencia de amenazas | MITRE ATT&CK en formato STIX | Catálogo local para consultas por identificador y relaciones del modelo | Importación local descrita; la carga real de una colección completa en el equipo del operador no está verificada. |
| Documentos | Extracción PDF, DOCX y formatos de texto | Lectura local, localizadores e indexación por expediente | OCR general y algunos formatos adicionales no están implementados. |
| Proveedores de planificación | Ollama y servicio de IA remoto opcional | Asistencia acotada para proponer planes | Opcional; no sustituye la aprobación humana ni ejecuta consultas por sí solo. |
| Análisis de evidencia | Reglas de procedencia, discrepancias y grafo | Organización de observaciones para revisión | No produce una probabilidad calibrada de verdad ni confirma identidades. |

## Separación de versiones y ramas

Las tecnologías y funciones anteriores no comparten todas el mismo estado. El Director con DAG, la persistencia básica y los especialistas parciales se describen en OSTIN `main @ 174f7df5` (versión de fuente declarada 0.8.0). La capa ampliada de entidades, relaciones, hipótesis, temporalidad, servicios de inteligencia, gestor unificado de proveedores y contrato de dossier se encuentra en la rama `feat/intelligence-core-2026-12-07 @ 7e47bef6`, sin integración en main.

Los nombres de herramientas no implican instalación disponible, ejecución real ni validación de extremo a extremo. Los adaptadores simulados se utilizan en pruebas para comprobar la lógica sin consultar objetivos ni fuentes remotas reales. La compatibilidad con el entorno del operador y la ejecución de conectores reales deben verificarse como resultados separados.

No se publican aquí números de versión de dependencias, rutas de configuración, parámetros de despliegue ni detalles internos de implementación.
