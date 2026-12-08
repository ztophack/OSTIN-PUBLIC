# Misión y objetivos

La misión de OSTIN es ayudar al operador a organizar investigaciones OSINT autorizadas mediante especialistas delimitados, persistencia local y resultados cuya procedencia y limitaciones puedan revisarse. El sistema debe reducir la fragmentación entre herramientas sin ampliar por sí mismo el alcance de una investigación ni sustituir la decisión humana.

## Objetivos verificables

1. **Orquestación:** cada investigación debe conservar un objetivo, un plan, tareas identificables y su estado final. Las dependencias deben ejecutarse respetando el grafo validado y los fallos deben propagarse de forma explícita.
2. **Autorización:** toda consulta de red debe estar ligada a la tarea y al alcance aprobados. Los casos sin permiso, con permiso incoherente o de operación activa deben detenerse antes de iniciar el conector.
3. **Procedencia:** cada observación exportable debe permitir identificar fuente, tarea, agente, momento, límites y artefacto asociado cuando exista. Los resultados sin procedencia suficiente no deben presentarse como evidencia confirmada.
4. **Persistencia:** los expedientes, observaciones y artefactos deben sobrevivir al cierre de la aplicación y las migraciones deben preservar los datos existentes.
5. **Verificación:** el análisis debe distinguir coincidencia, convergencia, discrepancia, relación e hipótesis. Ninguna evaluación debe confirmar por sí sola una hipótesis.
6. **Expediente:** el informe exportado debe validar su estructura, coherencia, referencias y hashes aplicables; la validación formal no debe presentarse como prueba de veracidad.
7. **Compatibilidad:** instalación, persistencia y flujos principales deben superar pruebas en los sistemas y versiones declarados como compatibles, incluida una validación local documentada en Windows 11 cuando ese sea el entorno de destino.
8. **Calidad:** cada release debe identificar el commit fuente, los resultados de CI, las pruebas omitidas o bloqueadas y las limitaciones conocidas.

## Criterio propuesto de terminación para OSTIN 0.9.0

La versión 0.9.0 no se ha verificado como release publicada. Para considerarla terminada, el proyecto debería demostrar: ocho roles con criterios de aceptación explícitos; recorridos de extremo a extremo repetibles con adaptadores controlados; bloqueo efectivo de consultas no autorizadas; persistencia y exportación coherentes; gestión segura de fallos y cancelación; pruebas automatizadas aprobadas en la matriz soportada; ejecución funcional de la interfaz en el entorno objetivo; y documentación que concuerde con el commit liberado.

Los resultados sintéticos y las pruebas de CI deben identificarse como tales. La validación de conectores reales, de Windows local y de cualquier integración externa debe registrarse por separado. Un componente no se considera terminado solo porque exista código o una prueba aislada.
