# Memoria y continuidad

En OSTIN deben distinguirse dos formas de continuidad: la persistencia de las investigaciones del operador y la memoria técnica utilizada para mantener el desarrollo del proyecto. No son el mismo componente ni debe suponerse que están integrados.

## Continuidad de las investigaciones

La aplicación principal conserva localmente los expedientes, planes, ejecuciones, eventos, observaciones y referencias a artefactos. La base de datos y los datos de trabajo permanecen en el entorno del operador. Al volver a abrir la aplicación, la persistencia permite recuperar el expediente y revisar los resultados almacenados, en lugar de depender exclusivamente de la conversación o de la memoria del modelo.

Los eventos del Director registran hitos de ejecución y estados de tareas. Los artefactos y sus hashes facilitan revisar qué resultado se conservó. La continuidad de una investigación depende de preservar los datos locales y sus copias de seguridad; no implica que OSTIN sincronice automáticamente expedientes con un servicio remoto.

Las capacidades de respaldo, restauración y recuperación deben verificarse en el entorno concreto antes de confiarles la única copia de una investigación. La validación en el Windows 11/NTFS del operador no está acreditada en la referencia actual.

## Continuidad del desarrollo

Existe un repositorio técnico complementario, separado del producto, destinado a conservar decisiones, eventos, resultados de pruebas, historial y handoffs entre sesiones de desarrollo. Su documentación describe un ledger estructurado, búsquedas, snapshots con hashes, herramientas de línea de comandos y una interfaz MCP. Es una memoria de ingeniería, no una base de datos de investigaciones de usuarios.

La revisión de su estado del 8 de diciembre de 2026 confirma que contiene funcionalidades implementadas y pruebas registradas, pero también limitaciones pendientes: ejecución desde un clon Windows privado, sincronización Git autenticada y validación de operaciones MCP concretas. No se verificó que el runtime de OSTIN consuma directamente esa memoria ni que exista una sincronización automática entre la aplicación de investigación y el repositorio de continuidad.

## Reglas de continuidad

La continuidad fiable requiere registrar fecha, versión, rama, commit, cambios, pruebas, limitaciones y próxima acción. Los datos históricos deben conservar su procedencia; una declaración comunicada no debe convertirse en resultado probado sin reproducirla. Ante una sincronización no confirmada, el estado debe quedar explícitamente pendiente.

Esta documentación no promete memoria ilimitada, aprendizaje automático persistente ni transferencia automática entre agentes. Describe la persistencia local existente y separa de ella la memoria técnica de desarrollo.
