# Arquitectura conceptual

OSTIN se organiza alrededor de un plano de coordinación y varios ejecutores especializados. En la versión principal 0.8.0, el Director recibe el objetivo, construye un plan, controla el despacho, comprueba los permisos exigidos y coordina la fase de verificación. Un grafo estático de dependencias permite validar tareas, detectar ciclos y despachar las que están listas. La ejecución mantiene concurrencia acotada y un paso final de análisis.

Los siete especialistas cubren dominios distintos: identidad digital, huella web, infraestructura, fuentes institucionales, organizaciones, documentos y verificación. No se delegan trabajo entre sí ni amplían por sí mismos el alcance autorizado. Reciben tareas delimitadas y devuelven resultados estructurados con estado, observaciones, artefactos, advertencias y procedencia.

La persistencia local conserva expedientes, planes, ejecuciones, eventos, observaciones y referencias a artefactos. La capa de análisis examina los resultados almacenados y construye vistas derivadas, como evaluaciones de evidencia y relaciones representables en un grafo. Estas vistas deben poder reconstruirse sin alterar las observaciones ni los artefactos originales. La interfaz Streamlit expone el trabajo al operador y permite revisar el plan, sus resultados y la información asociada.

El flujo conceptual es:

```mermaid
flowchart TD
    O[Operador: objetivo y alcance] --> D[Director]
    D --> P[Plan y tareas delimitadas]
    P --> A[Control de autorización]
    A --> S[Especialistas]
    S --> R[Observaciones y artefactos]
    R --> V[Verificación y análisis]
    V --> DB[(Expediente local)]
    DB --> UI[Revisión en la interfaz]
    UI --> X[Informe o dossier]
```

El Director con DAG y el almacenamiento local pertenecen a la referencia `main @ 174f7df5`; el DAG fue validado en CI en el commit `fa49408124b70b237d4033375105049c900406ee`. El modelo adicional de entidades, relaciones, temporalidad e hipótesis, así como su inyección en el Director, está desarrollado en la rama `feat/intelligence-core-2026-12-07 @ 7e47bef6be054e23af7ee7a9d94824b575bbe365`, pero no se ha integrado en `main`. El contrato ampliado de dossier también permanece en desarrollo.

Por tanto, el diagrama representa la arquitectura funcional general, no una afirmación de que todos los nodos estén completados o conectados en la versión publicada. Consulta [Capacidades](capabilities.md), [Modelo de inteligencia](intelligence-model.md) y [Limitaciones](known-limitations.md) para distinguir la implementación actual de las ampliaciones en rama.
