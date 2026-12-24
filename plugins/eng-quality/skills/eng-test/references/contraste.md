# Un archivo correcto en la cuenta equivocada

Una suite crea dos exportaciones listas y comprueba que la consulta devuelve el estado «lista» y un archivo no vacío. Una implementación que devuelve siempre el primer archivo cumple ambas aserciones.

## Preparación

Usa datos sintéticos. A tiene el informe 7 con una fila «norte». B tiene el 7 con una fila «sur» y el 8 con «oeste». C no tiene informes. El contrato permite variar los finales de línea del CSV.

| Secuencia | Observación exigida | Fallo que distingue |
| --- | --- | --- |
| Consultar A/7 y luego B/7 en la misma instancia | La segunda descarga contiene solo «sur» | Caché indexada por número sin cuenta |
| Consultar B/7 y luego B/8 | La segunda descarga contiene solo «oeste» | Caché indexada por cuenta sin número |
| Consultar A/7 y luego C/7 | C recibe ausencia y ningún archivo | Reutilizar un resultado ajeno ante un fallo de búsqueda |
| Volver a consultar B/7 sin cambios | B recibe «sur» de nuevo | Rechazar todas las consultas repetidas |

## Contraste en una copia aislada

Con la versión correcta, ejecuta los casos sin compartir estado entre filas de la tabla. Dentro de cada fila conserva la misma caché. Retira la cuenta de la clave en la copia y verifica que la primera secuencia falla por el contenido recibido. Si sigue pasando, comprueba que ambas llamadas atraviesen la caché y que el doble no entregue directamente el archivo esperado.

Como alternativa válida, cambia los finales de línea del CSV. Si la prueba compara bytes y falla, analiza las filas según el formato pactado. Mantén la comparación exacta cuando el propio contrato exija igualdad de bytes. Repite sobre el candidato original y registra los resultados reales.
