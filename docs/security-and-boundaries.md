# Seguridad y límites operativos

OSTIN está diseñado para investigaciones locales y consultas de fuentes permitidas, no para operaciones indiscriminadas. La seguridad depende tanto de los controles del programa como de la configuración, los permisos y las decisiones del operador.

## Autorización

Las consultas de red requieren una aprobación específica ligada a la tarea y a su alcance. Una autorización no debe poder reutilizarse libremente para otro objetivo o acción. La planificación por sí sola no concede permiso ni inicia consultas. Los casos sin autorización válida deben detenerse antes de invocar el conector.

Las operaciones activas de intrusión, explotación y escaneo están fuera del alcance admitido y se bloquean en el modelo operativo documentado. Los resultados de pruebas con adaptadores simulados demuestran el comportamiento del flujo probado, no la seguridad absoluta del entorno.

## Fuentes y transporte

Los conectores de red descritos para la versión principal están orientados a consultas pasivas y de solo lectura. Se documentan restricciones de destinos, uso de HTTPS, tratamiento conservador de redirecciones y límites de transferencia. Consultar una fuente pública sigue transmitiendo el dato de búsqueda a ese proveedor; el operador debe considerar qué información introduce en una consulta.

Los documentos aportados se procesan localmente según la descripción del proyecto. La asistencia opcional de proveedores de IA debe limitar el contexto enviado y no debe recibir archivos o datos de investigación que no sean necesarios y hayan sido autorizados.

## Integridad y procedencia

Los artefactos y observaciones deben conservar hashes, origen y relación con la ejecución. Un hash permite detectar cambios de contenido, pero no acredita veracidad, autoría o autenticidad de una publicación. Los resultados replicados por varios sitios tampoco demuestran que las fuentes sean independientes.

## Límites de confianza

La aplicación y sus componentes cargados forman parte del entorno de confianza. No debe suponerse que un objeto de autorización dentro del proceso sea una prueba criptográfica de identidad frente a código arbitrario ejecutado en ese mismo proceso. La carga de extensiones no confiables requeriría una frontera de aislamiento adicional, que no se considera validada aquí.

La rama de desarrollo documenta endurecimiento adicional de permisos y pruebas negativas. No se debe atribuir ese trabajo a la versión principal hasta que se integre. La integración de un autorizador de identidad humana para la revisión de hipótesis tampoco está completada.

No se ha realizado una auditoría DLP completa ni se afirma ausencia absoluta de vulnerabilidades. Para reportar problemas de seguridad, consulta [SECURITY.md](../SECURITY.md) cuando se publique en la fase final.
