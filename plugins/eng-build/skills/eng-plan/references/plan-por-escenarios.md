# Plan de ejemplo para exportaciones por cuenta

Ejemplo ficticio. La aplicación web ya permite consultar exportaciones. El nuevo comando de consola debe consultar la misma operación. Dos cuentas pueden usar el mismo número de exportación. En este ejemplo el contrato exige ocultar si existe un informe ajeno.

| Requisito y fuente | Garantía | Caso decisivo |
| --- | --- | --- |
| REQ-1 · petición de soporte | INV-1 · cada cliente descarga su propio archivo | CASO-1 · A y B tienen el informe 7 listo, con contenidos distintos. B debe recibir el contenido de B por ambos canales. |
| REQ-2 · política de acceso | INV-2 · una cuenta sin el informe recibe la misma respuesta que ante un identificador inexistente | CASO-2 · si solo A tiene el 7, B recibe el error de ausencia y ningún enlace de descarga. |
| REQ-3 · contrato web vigente | INV-3 · una exportación en curso conserva su estado | CASO-3 · B tiene el 7 pendiente y A lo tiene listo. B observa «pendiente» sin archivo. |

## Trabajo propuesto

1. **Fijar el comportamiento de referencia.** Ejecutar los tres escenarios en la web con cuentas sintéticas y comprobar de dónde viene la identidad. Si el servidor solo admite un número global, revisar el contrato antes de construir el cliente.
2. **Conectar la consulta de consola.** Resolver la cuenta desde la sesión validada y delegar al mismo caso de uso de consulta. Comprobar contenido, error y estado desde el punto de entrada del comando. El comando necesita el contrato del paso anterior.
3. **Comprobar la entrega.** Ensayar el ejemplo de ayuda con dos perfiles locales. Ejecutar los tres casos en los dos canales sobre la versión final y verificar la instalación desde el paquete que se distribuye.

La preparación de datos puede avanzar mientras se confirma el formato del comando. La publicación queda fuera del encargo. Los seis resultados de canal están pendientes. Si la web ya devuelve contenido de otra cuenta, registrar el defecto previo y decidir su alcance antes de atribuirlo al comando.

En un plan real sustituye las fuentes ilustrativas por referencias consultables y los ensayos por los comandos del proyecto. Evita inventar una ruta de CI cuando aún no se conoce el repositorio.
