# Decisión ilustrativa sobre una caché compartida

La aplicación web y un proceso de correo entregan archivos exportados. Cada cuenta asigna sus propios números. El servidor de datos usa cuenta y número, pero los dos consumidores consultan antes una caché compartida. Se propone incorporar una tercera entrada por consola.

**Caso decisivo.** A y B tienen el informe 7 con contenidos diferentes. La web consulta el de A. El proceso de correo pide el de B antes de que expire la primera entrada.

| Alternativa | Resultado en el caso decisivo | Coste que permanece |
| --- | --- | --- |
| Añadir la cuenta solo en la consola | Web y correo todavía pueden compartir la clave 7 | Cada nuevo consumidor debe recordar la regla |
| Resolver la identidad en el adaptador común de caché | Los tres canales distinguen los archivos si emplean el adaptador | La cuenta validada debe llegar explícitamente al adaptador |
| Usar una caché independiente por cuenta | El aislamiento se conserva si el enrutamiento selecciona la instancia correcta | Gestionar instancias, límites y ciclo de vida por cuenta |

**Elección condicionada.** Preferir el adaptador si todos los lectores y escritores pasan por él y la caché es compartida. Buscar accesos directos desde los procesos de fondo antes de concluir. Si el servicio ya separa físicamente las cuentas, verificar la selección de la instancia antes de imponer una segunda partición.

**Transición.** Usar un espacio de claves nuevo y descartar las lecturas ambiguas del anterior. Mientras existan lectores antiguos, aislarlos o desactivar su caché. Estimar la carga de las consultas sin caché. Una reversión que reactive lectores ambiguos reintroduce el problema.

**Prueba de la decisión.** Alternar los tres canales en un entorno controlado. Verificar el contenido entregado en cada cuenta y repetir con un informe inexistente en B. Medir el acceso al almacén solo si la reutilización de la caché forma parte de la garantía.
