# Comprobar el producto entregado

En una migración, contrasta incluso un dictamen favorable con la petición original del usuario. Precisa qué aplicación debe ofrecer la función y qué separaciones se autorizaron.

Si se migra la aplicación completa, reconstruye sus responsabilidades desde el origen. Revisa, si existen, lanzadores y procesos secundarios, tareas periódicas, reintentos, exclusión de ejecuciones simultáneas, importaciones, datos y configuración. Para cada una contrasta la evidencia original con la activación y el efecto en destino o con una omisión acordada. Una llamada manual no demuestra que una tarea se ejecute automáticamente.

- Incluye las capacidades que el entorno de origen proporciona sin declaraciones explícitas, como métodos HTTP, documentación o esquemas generados. Comprueba el acceso de un consumidor y el contenido servido. Distingue los contratos publicados de los detalles internos.
- Si hay un único responsable de una tarea, verifica el relevo durante una operación en curso. En el entorno de prueba, pausa al primero antes de confirmar el efecto, transfiere la responsabilidad, deja que ambos terminen y comprueba el resultado persistido. Que dos arranques no puedan coincidir no garantiza que el anterior pierda el permiso de escritura.

1. Desde el arranque de la versión base, sigue la actualización hasta el punto de entrada que distribuye el candidato. Comprueba el empaquetado, las dependencias activas, las migraciones aplicables y el enrutamiento efectivo. Identifica dónde se conecta o se pierde la función.
2. Reproduce en esa entrega una operación previa que deba conservarse y otra nueva. Comprueba sus efectos desde los accesos previstos. Un cambio de punto de entrada puede mantener ambas y un servicio separado puede ser el destino solicitado.
3. Si la aplicación requerida no ofrece la función y solo funciona un ejemplo paralelo, señala el incumplimiento aunque pasen sus pruebas. Si no puedes determinar qué ruta se activa, deja abierto el veredicto e indica qué falta.
