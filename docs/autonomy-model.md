# Modelo de autonomía

La autonomía de OSTIN se limita a coordinar y ejecutar tareas dentro del objetivo, alcance y permisos definidos por el operador. No equivale a libertad para investigar cualquier sujeto, ampliar una consulta o decidir qué acciones externas son aceptables.

## Actividades automatizadas

El Director puede estructurar un objetivo en tareas, seleccionar especialistas permitidos, validar dependencias, ordenar el trabajo y coordinar ejecuciones con concurrencia acotada. Los especialistas pueden procesar documentos localmente o preparar consultas pasivas dentro de su ámbito. Los resultados se normalizan y se entregan a la fase de verificación. El sistema puede registrar eventos, conservar resultados y, ante fallos transitorios explícitos, permitir una replanificación delimitada.

Un proveedor de IA puede asistir en la planificación cuando está habilitado. Esa asistencia no debe confundirse con autorización: la planificación no inicia por sí sola las consultas externas. El plan debe quedar expuesto al operador y las acciones de red necesitan una aprobación específica antes de su ejecución.

## Intervención humana

El operador define el objetivo y el alcance, revisa las tareas propuestas y concede las autorizaciones exigidas. También debe valorar resultados ambiguos, discrepancias, relaciones que puedan tener varias explicaciones y conclusiones de impacto. La confirmación de hipótesis requiere una revisión humana trazable; en la rama de Intelligence Core, el adaptador real de autorización humana sigue pendiente y la confirmación falla cerrada cuando no está disponible.

Las operaciones activas de intrusión, explotación o escaneo no forman parte del alcance habilitado. La cancelación del Director es cooperativa: puede impedir que se despachen tareas pendientes, pero no debe presentarse como capacidad garantizada de interrumpir instantáneamente cualquier operación síncrona ya iniciada.

## Autonomía de investigación y autonomía de decisión

OSTIN pretende automatizar tareas repetibles de recopilación autorizada, estructuración, persistencia y análisis preliminar. No pretende decidir por el operador que una identidad está demostrada, que una hipótesis es cierta o que una acción de red está permitida. La autonomía de investigación organiza el trabajo; la autoridad para aprobar acciones y aceptar conclusiones permanece en manos humanas.

El Director y los especialistas siguen clasificados como parciales. El funcionamiento end-to-end con fuentes reales y la validación local de la interfaz no se han acreditado para el HEAD actual.
