# Limitaciones conocidas

Esta página evita que la existencia de código, una prueba aislada o una descripción de diseño se interpreten como capacidad terminada.

## Limitaciones de la versión principal

- Los ocho roles lógicos —Director y siete especialistas— están clasificados como parciales; ninguno está aceptado como completo de extremo a extremo.
- La interfaz existe, pero no se verificó una prueba end-to-end en navegador sobre Windows 11 del operador.
- Los runners Windows de GitHub no demuestran compatibilidad real con el equipo Windows 11/NTFS del operador.
- Los conectores de fuentes públicas se prueban principalmente con respuestas simuladas; no se ha demostrado disponibilidad remota actual mediante las pruebas sintéticas.
- Las menciones de BORME no certifican inscripción, vigencia, administradores ni titularidad.
- La convergencia entre hosts no demuestra independencia de fuentes. El grafo solo debe reflejar relaciones explícitas sustentadas.
- La extracción documental no incorpora OCR general ni garantiza interpretación perfecta de tablas o documentos complejos.
- La importación de colecciones completas de inteligencia de amenazas en el entorno real del operador está pendiente de validación.
- La cancelación del Director es cooperativa y no garantiza cortar inmediatamente toda llamada síncrona ya iniciada.

## Limitaciones de la rama de desarrollo

- Intelligence Core y su integración con el Director no están integrados en main.
- El HEAD actual de desarrollo contiene suites ampliadas, pero no se localizó una ejecución CI asociada a ese HEAD.
- Las pruebas E2E sintéticas con adaptadores simulados no prueban conectores reales ni consultas OSINT en vivo.
- El adaptador de autorización humana para confirmar hipótesis no está implementado/verificado. Sin él, la confirmación debe fallar cerrada.
- La exportación y validación ampliadas de expedientes permanecen en una rama de desarrollo y en PR pendiente.
- El gestor unificado de proveedores de IA está en rama; no se verificó una llamada remota real sobre el HEAD actual.

## Limitaciones de trazabilidad y continuidad

- No se pudo recuperar el log completo de los 200 commits que separan la rama de desarrollo de main; se dispone de una comparación de árboles y una búsqueda parcial.
- Los proyectos conversacionales colaboradores citados en la guía de continuidad no fueron accesibles para inspección en esta sesión.
- La memoria técnica de desarrollo es independiente de la persistencia de investigaciones. No se verificó integración automática entre ambas.
- La validación heurística de patrones sensibles no es una auditoría DLP completa ni demuestra ausencia absoluta de información confidencial.

## Límites funcionales deliberados

OSTIN no debe:

- atribuir una cuenta o identidad por una coincidencia aislada;
- convertir automáticamente una mención documental en una relación de titularidad;
- confirmar una hipótesis solo por su evaluación automática;
- tratar un hash como prueba de autenticidad o veracidad;
- iniciar operaciones activas de intrusión, explotación o escaneo;
- ampliar por sí mismo el objetivo o alcance autorizado.

Estas limitaciones se revisarán cuando exista nueva evidencia en la rama principal. Ver [Capacidades](capabilities.md) y [Estado del proyecto](project-status.md).

## Verificación pendiente de la rama de desarrollo

- El HEAD `54d053fa6dc5fe1b4427569dfc38bb1581042bfd` está publicado pero no se ejecutaron sobre él `compileall`, `tests/unittest_runner.py` ni `pytest -m "not slow" -q`. El paquete de verificación preparado tiene SHA-256 `38c9eb934fd4c0c027422657bb65aee6ee3c2b2562258cf391f18dad97feab65` y contiene `VERIFY_HEAD_54D053F.ps1`.
- El bloqueo fue de entorno, no un fallo de tests demostrado. No hay un resultado PASS ni FAIL del HEAD 54d053f; no reutilizar resultados históricos de otro SHA.
- Los commits posteriores de la rama de desarrollo añaden `ReviewerAuthorizerCLI`, integración a través de `IntelligenceServices` y un E2E local de PDF para Documentos. Sus nuevas pruebas están escritas e incorporadas al runner, pero tampoco se han ejecutado.
- `ReviewerAuthorizerCLI` depende de la identidad local visible mediante `getpass.getuser()`, una allowlist y confirmación interactiva. Es un gate de operador local; no es autenticación criptográfica, OIDC/LDAP ni un mecanismo apto por sí solo para un entorno multiusuario no confiable.
- El E2E de Documentos utiliza un PDF sintético y no consulta fuentes externas. No demuestra OCR, interoperabilidad con PDFs escaneados ni conectividad OSINT real.
- La compatibilidad con Windows 11/NTFS, la ejecución real de conectores y las consultas OSINT live continúan pendientes de validación.
