# OSTIN — Public Knowledge Hub

Este repositorio presenta OSTIN de forma independiente, comprensible y verificable. Su finalidad es explicar la identidad del proyecto, sus objetivos, su arquitectura conceptual, sus capacidades y su evolución sin reproducir el repositorio de desarrollo.

La documentación pública se redacta a partir de referencias técnicas identificadas y distingue entre diseño, implementación, pruebas, integración y validación. No es una distribución ejecutable ni una copia del código de OSTIN.

## Qué es OSTIN

OSTIN es una plataforma local de investigación OSINT orientada a investigaciones legítimas basadas en fuentes públicas, documentación aportada por el operador y consultas técnicas expresamente autorizadas.

El proyecto pretende reducir la fragmentación del trabajo de investigación. Los resultados procedentes de herramientas y fuentes distintas deben conservar su contexto, sus límites y la relación con la tarea que los produjo. La información debe poder revisarse: qué se observó, de dónde procede, cuándo se obtuvo y qué aspectos siguen sin confirmar.

## Modelo funcional

La arquitectura lógica documentada organiza el trabajo alrededor de un **Director** y **siete especialistas**. El Director coordina el objetivo, el plan y las tareas. Los especialistas cubren dominios de investigación diferenciados y devuelven observaciones estructuradas. La función de verificación examina procedencias, convergencias, discrepancias y límites de las observaciones disponibles.

La persistencia local está orientada a conservar expedientes, eventos, observaciones y referencias a artefactos. La interfaz principal se describe sobre Streamlit y el almacenamiento utiliza SQLite. La disponibilidad real y el grado de terminación de cada componente no deben deducirse de esta descripción general: se detallan en las capacidades, el estado del proyecto y las limitaciones.

## Estado y alcance de esta documentación

La documentación de referencia declara la versión de fuente **0.8.0** en la rama principal del proyecto de desarrollo. El inventario funcional clasifica los ocho roles lógicos como parciales; no declara ocho agentes completos.

Algunas ampliaciones —como el modelo explícito de entidades, relaciones, temporalidad e hipótesis, servicios adicionales conectados al Director y el contrato ampliado de expediente— se describen como trabajo presente en una rama de desarrollo y no integrado en `main`. No deben interpretarse como capacidades liberadas ni como funcionalidades verificadas en el entorno del operador.

El contenido de este repositorio es una fotografía documental fechada. No equivale a una auditoría exhaustiva de todos los módulos, servicios, pruebas, integraciones o pull requests. Tampoco afirma que las pruebas funcionales de OSTIN se hayan ejecutado durante la preparación de esta documentación.

## Guía de lectura

Para obtener una visión general, comienza por la descripción del proyecto y la visión. Después consulta las capacidades y el estado junto con las limitaciones. Para comprender el funcionamiento previsto, continúa con la arquitectura, el modelo de inteligencia, la gestión del conocimiento y la memoria. Termina con el modelo de autonomía, seguridad, tecnologías y roadmap.

Las capacidades y el estado nunca deben leerse de forma aislada de las limitaciones. Una descripción de diseño no demuestra implementación; la existencia de código no demuestra integración; una prueba aislada no demuestra validación en producción.

## Índice documental

### FASE B — identidad, misión y capacidades

- [Descripción general del proyecto](docs/project-overview.md): propósito, alcance, modelo funcional y límites generales.
- [Capacidades y estado verificable](docs/capabilities.md): capacidades parciales, ampliaciones en rama y evidencia disponible.
- [Visión](docs/vision.md): dirección técnica y principios de evolución.
- [Misión y objetivos](docs/mission-and-objectives.md): objetivos verificables y criterios propuestos.

### FASE C — arquitectura, inteligencia y controles

- [Arquitectura general](docs/architecture-overview.md): componentes, responsabilidades y relaciones.
- [Modelo de inteligencia](docs/intelligence-model.md): observaciones, entidades, relaciones, hipótesis y verificación.
- [Gestión del conocimiento](docs/knowledge-management.md): organización, procedencia y tratamiento de información.
- [Memoria y continuidad](docs/memory-and-continuity.md): separación de memoria técnica, contexto y persistencia de expedientes.
- [Modelo de autonomía](docs/autonomy-model.md): planificación, delegación, permisos y supervisión humana.
- [Seguridad y límites](docs/security-and-boundaries.md): autorización, restricciones operativas y salvaguardas.
- [Pila tecnológica](docs/technology-stack.md): tecnologías y dependencias declaradas.

### FASE D — estado, mantenimiento y referencia

- [Roadmap](docs/roadmap.md): prioridades y criterios para avanzar; no es una promesa de fechas.
- [Estado del proyecto](docs/project-status.md): situación documentada, integraciones y verificaciones pendientes.
- [Limitaciones conocidas](docs/known-limitations.md): restricciones técnicas, evidenciales y operativas.
- [Glosario](docs/glossary.md): vocabulario utilizado en la documentación.
- [Changelog](CHANGELOG.md): alcance de los cambios documentales.
- [Contribuir](CONTRIBUTING.md): pautas para proponer cambios en la documentación.
- [Seguridad](SECURITY.md): límites y comunicación de cuestiones de seguridad.
- [Validación documental automatizada](.github/workflows/documentation-validation.yml): workflow para formato y enlaces.

### Continuidad de la publicación

- [Estado de continuidad](docs/_internal/HANDOFF_STATE.md): inventario, procedencia, publicación y verificaciones de esta entrega.
- [Manifiesto de hashes](MANIFEST.md): SHA-256 de los archivos publicados, calculados sobre sus bytes UTF-8 exactos.

## Cómo interpretar las afirmaciones

Los documentos utilizan las siguientes distinciones cuando resultan relevantes:

- **Especificado:** existe un requisito o diseño documentado.
- **Propuesto:** existe una propuesta que todavía no se ha aceptado como implementación.
- **Implementado:** existe código o un componente desarrollado.
- **Probado:** una prueba identificable se ha ejecutado y su resultado está registrado.
- **Integrado:** el cambio forma parte de la rama o composición de referencia indicada.
- **Validado:** se ha comprobado frente a criterios de aceptación definidos.
- **Aceptado:** existe una decisión explícita de aceptación.
- **Release:** forma parte de una versión publicada identificable.

Que exista código, una descripción o una prueba aislada no demuestra por sí solo que una capacidad esté terminada ni que funcione en producción. Las fechas, ramas y commits acompañan a las afirmaciones que dependen de un estado concreto; cuando la evidencia no está disponible, se indica como pendiente o no verificada.

## Seguridad, autorización y uso previsto

OSTIN está pensado para investigaciones delimitadas y legítimas. Las consultas técnicas deben respetar permisos específicos y los límites definidos para cada tarea. El sistema no debe ampliar por sí mismo el objetivo autorizado.

Este repositorio no debe incorporar código fuente, instrucciones internas de agentes, prompts internos, configuraciones sensibles, datos de investigaciones, credenciales ni detalles que aumenten innecesariamente la superficie de ataque. Las descripciones públicas deben mantenerse en el nivel funcional y conceptual.

OSTIN no es un sistema de atribución automática de identidades, un registro oficial, una herramienta de certificación de hechos ni un sustituto del juicio humano. Una coincidencia entre fuentes no demuestra por sí sola independencia, propiedad o autoría. Una hipótesis evaluada no debe confundirse con una hipótesis confirmada.

El alcance documentado excluye operaciones activas de intrusión, explotación o escaneo. Los límites de las consultas pasivas y de los conectores se describen en las capacidades y en los documentos de seguridad.

## Procedencia y calidad de la información

Las observaciones, los documentos y los artefactos deben conservar una procedencia suficiente para que otra persona pueda revisar su origen y su contexto. Las relaciones propuestas, las inferencias y las hipótesis deben permanecer diferenciadas de los hechos observados.

Un hash ayuda a identificar una secuencia exacta de bytes, pero no demuestra por sí solo la autenticidad, la integridad del origen ni la veracidad del contenido. Del mismo modo, una prueba sintética acredita únicamente el comportamiento cubierto por esa prueba y no sustituye una consulta externa real ni una validación en el entorno de uso.

## Mantenimiento de esta referencia

El estado puede cambiar cuando se integren cambios, se ejecuten nuevas pruebas o se validen conectores y entornos. Toda actualización debe identificar la fuente, la fecha, la rama o commit pertinente y las pruebas efectivamente realizadas.

Los cambios documentales deben conservar la coherencia entre capacidades, estado, limitaciones y roadmap. Si una afirmación no puede contrastarse, debe marcarse como no verificada o pendiente de confirmar en lugar de presentarse como un hecho.
