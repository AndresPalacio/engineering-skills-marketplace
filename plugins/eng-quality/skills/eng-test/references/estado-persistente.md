# Pruebas con estado persistente

Aplica solo los puntos que correspondan al cambio.

- En una prueba de persistencia, usa una instancia desechable por agente con el esquema del producto. Repite con el motor la entrada que ejercitó el doble. Comprueba valores nulos y falsos, límites de tipo, ausencia y conflictos. Cuenta las escrituras fuera del doble y verifica el estado desde otra conexión. Si no puedes ejecutar esta parte, deja abierto el efecto en almacenamiento.
- Cuando una migración debe conservar información, parte del esquema anterior con registros creados antes de actualizar. Comprueba su lectura tras aplicar la migración real. En una copia aislada omite solo la transferencia inicial y repite la suite. Si la variante sobrevive, registra la brecha de pruebas por separado del resultado de la actualización real.
- Para lotes con progreso compartido, omite una clave esperada en una respuesta válida y comprueba qué se vuelve a solicitar y qué se recupera. Compara claves y valores con una expectativa independiente del filtro bajo prueba. Conserva un caso de ausencia permitida cuando el contrato lo contemple.
