# Convertir un incidente en una comprobación reutilizable

Busca primero una solución local por síntoma, módulo y condición de fallo. Si ya existe, verifica que cubra el caso nuevo. Actualiza la fuente existente cuando el encargo lo permita. En caso contrario entrega la propuesta en el informe. Excluye credenciales, datos de usuarios y trazas privadas.

## Ejemplo ficticio

**Síntoma.** Al consultar la exportación 7, B recibió un archivo de A. La incidencia desapareció al vaciar la caché.

**Condición y causa.** La consulta al almacén distinguía la cuenta. La caché compartida usaba únicamente el número de exportación. El segundo acceso evitaba la consulta al almacén. Dos solicitudes de la misma cuenta habían ocultado el problema.

**Prueba que lo distingue.** Preparar en dos cuentas el mismo número con archivos diferentes. Consultar A y luego B sin vaciar la caché. Comprobar los bytes de cada archivo. Repetir en sentido inverso con una caché inicialmente vacía. Como control, pedir dos veces el archivo de B.

**Cambio y alcance.** Incluir la cuenta validada en la clave de cada lectura y escritura compartida. Comprobar qué lectores siguen usando claves antiguas durante una actualización. Una caché privada por cuenta ya separada por construcción puede usar el número local.

**Destino del aprendizaje.** Guardar la regresión junto al consumidor que atraviesa la caché. Si hay más almacenes con claves de ámbito local, proponer una pregunta de revisión sobre la identidad completa. Evitar una regla que obligue a todas las claves a tener dos campos.

## Evidencia para futuras consultas

Relaciona la prueba con la versión donde falló y la que la corrigió. Adjunta la observación que haría obsoleta la recomendación, por ejemplo una garantía de unicidad global exigida por el almacén y respetada por todos los productores. Una coincidencia de nombres entre dos incidentes no basta para reutilizar la causa.
