# OSTIN — Public Knowledge Hub

Este repositorio presenta OSTIN de forma independiente, comprensible y verificable. Su finalidad es explicar la identidad del proyecto, sus objetivos, su arquitectura conceptual, sus capacidades y su evolución sin reproducir el repositorio de desarrollo.

La documentación pública se redacta de nuevo a partir de referencias verificadas. No es una distribución ejecutable ni una copia del código de OSTIN.

## Qué es OSTIN

OSTIN es una plataforma local de investigación OSINT orientada a investigaciones legítimas basadas en fuentes públicas, documentación aportada por el operador y consultas técnicas expresamente autorizadas.

Su diseño documentado organiza el trabajo alrededor de un **Director** y **siete especialistas**. El Director coordina el plan y las tareas; los especialistas realizan trabajos de dominio y devuelven observaciones estructuradas. El modelo lógico contabiliza ocho roles cuando se incluye la función de verificación y análisis.

La información producida se orienta a mantener procedencia, límites y relación con la investigación correspondiente. La documentación de desarrollo describe persistencia local, conservación de artefactos y normalización de observaciones; el grado de terminación de cada componente debe consultarse en el estado del proyecto y no deducirse de esta descripción general.

## Referencia técnica de esta edición

| Campo | Referencia comprobada |
|---|---|
| Fecha de inspección | 2026-12-08 |
| Versión de fuente declarada en el README consultado | 0.8.0 |
| Tecnologías generales declaradas | Python, Streamlit y SQLite |
| Entorno objetivo declarado | Windows 11 |
| Organización lógica | Un Director y siete especialistas |
| Estado global comunicado por el inventario de agentes | 8 roles parciales; 0/8 declarados completos |

### Referencias Git utilizadas

- OSTIN: rama `feat/intelligence-core-2026-12-07`, commit `971bb23e9e5fe14ec83000a8b2c3674af12ccf73`.
- OSTIN `main`: commit `174f7df5398874c780a94a531ae58e84d3020b6d`.
- OSTIN-MEMORY: rama `docs/intelligence-core-sync-2026-12-08`, commit `23e32546bb4994eaa2b75b9405d3d809acbb3f15`.
- OSTIN-MEMORY `main`: commit `3bb5649cc1e14ff4b659fedf2198f0fa6e1cc0a0`.

La rama de OSTIN seleccionada estaba 199 commits por delante de `main` y no estaba por detrás en la comparación consultada. La rama de memoria seleccionada estaba tres commits por delante de su `main`. Por ello, esta edición identifica expresamente las ramas de referencia: no debe interpretarse como una declaración de que todos esos cambios estén integrados en `main`, publicados como versión o validados en un entorno operativo.

El README y el inventario de agentes de la rama de OSTIN consultada describen la versión de fuente 0.8.0 y clasifican los ocho roles como parciales. El estado detallado se revisará y reconciliará antes de publicar una ficha técnica más extensa.

## Cómo interpretar las afirmaciones

La documentación distinguirá, siempre que corresponda, entre:

- **Especificado:** existe un requisito o diseño documentado.
- **Propuesto:** existe una propuesta que todavía no se ha aceptado como implementación.
- **Implementado:** existe código o un componente desarrollado.
- **Probado:** una prueba identificable se ha ejecutado y su resultado está registrado.
- **Integrado:** el cambio forma parte de la rama o composición de referencia indicada.
- **Validado:** se ha comprobado frente a criterios de aceptación definidos.
- **Aceptado:** existe una decisión explícita de aceptación.
- **Release:** forma parte de una versión publicada identificable.

Que exista código, una descripción o una prueba aislada no demuestra por sí solo que una capacidad esté terminada ni que funcione en producción. Las fechas, ramas y commits acompañarán a las afirmaciones que dependan de un estado concreto.

## Límites de publicación

Este repositorio explica el proyecto sin exponer su implementación privada. No debe incorporar código fuente, instrucciones internas de agentes, prompts internos, configuraciones sensibles, datos de investigaciones, credenciales ni detalles que aumenten innecesariamente la superficie de ataque.

Las descripciones públicas deben ser funcionales y conceptuales. Cuando una afirmación no pueda contrastarse con el material disponible, se marcará como **no verificada** o **pendiente de confirmar**, en lugar de presentarla como un hecho.

## Guía de lectura

Este README es el punto de entrada. Las siguientes fases documentales incorporarán, después de su verificación, la visión y misión, el resumen del proyecto, las capacidades, la arquitectura conceptual, el modelo de inteligencia, la gestión del conocimiento, la memoria y continuidad, la autonomía, la seguridad, las tecnologías, el roadmap, el estado, las limitaciones y el glosario.

Para evaluar OSTIN, conviene leer el estado y las limitaciones junto a las capacidades: el objetivo del repositorio es ofrecer una descripción fiel, no una presentación promocional.

## Alcance de esta primera edición

Esta edición corresponde únicamente a la fase inicial de inspección y estructura. No constituye una auditoría exhaustiva de todos los módulos, servicios, pruebas, integraciones o pull requests. No se han ejecutado pruebas de OSTIN desde este ciclo documental. Los detalles funcionales y el estado de cada subsistema quedan pendientes de las siguientes fases de investigación.
