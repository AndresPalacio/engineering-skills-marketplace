---
name: eng-verify
description: Verifica hallazgos de revisión antes de un PR. Úsala para reproducir o refutar un defecto reportado, resolver discrepancias entre revisores o comprobar si una corrección cubre el incidente.
---

# Verificar un hallazgo de forma independiente

**Modo local.** Usa solo los archivos suministrados, el repositorio local y las herramientas ya instaladas. No accedas a la red ni descargues dependencias. Si faltan datos o herramientas, indica qué queda pendiente. Exige el mismo límite a los agentes que participen. Antes de usar Git, define `GIT_NO_LAZY_FETCH=1` y `GIT_ALLOW_PROTOCOL=file` en el proceso para evitar descargas en clones parciales. En diffs usa `--no-ext-diff --no-textconv`. Si faltan objetos, informa del límite.

Responde en el idioma del usuario. En una revisión conserva el proyecto intacto y ejecuta los experimentos en una copia aislada. Si el informe falta, identifica la afirmación concreta que motivó la corrección a partir del cambio y sus pruebas.

## Del informe a una predicción

1. Identifica la base, el candidato exacto y la versión que produjo la evidencia. Incluye cambios locales y configuración relevante. Si difieren, repite la comprobación sobre el candidato actual.
2. Formula cada hipótesis como una entrada alcanzable, un requisito con fuente y una consecuencia observable que lo incumpliría. Indica qué observación la refutaría. Distingue la existencia del defecto de su atribución al PR.
3. Si participan varios revisores, asigna el veredicto a alguien distinto del autor y del revisor original. Si trabajas solo, busca por separado la explicación alternativa más fuerte. Resuelve discrepancias por evidencia, sin contar votos.

## Revisar las conclusiones de otro agente

En una evaluación ciega, antes de ver el informe, entrega una lectura propia del candidato y los controles decisivos. Si el informe ya estaba disponible al empezar, declara esa limitación. A continuación contrasta cada afirmación, incluyendo descartes de alto impacto y motivos de una recomendación favorable. Comprueba que los casos demostrados sean alcanzables desde el consumidor declarado y que la corrección propuesta acepte las alternativas válidas.

Antes de refutar por falta de requisito, comprueba si recibiste las mismas fuentes que el primer revisor. Contrasta explícitamente el objetivo original con las guías y aserciones. Si el criterio solo aparece en la descripción del PR, verifica su alcance sobre el comportamiento observado. Si esa fuente falta o hay una ambigüedad decisiva, deja la atribución abierta y pide solo el texto pertinente. Registra cualquier cambio de veredicto tras una aclaración.

Registra por separado coincidencias, hallazgos que solo se confirmaron tras leer el informe, objeciones refutadas, dudas y omisiones del primer revisor. Una afirmación sobre un control de prueba no demuestra que el producto tenga ese fallo. Conserva el primer dictamen aunque la verificación lo cambie. Si hay una clave externa de evaluación, el coordinador la compara después de ambos dictámenes y puede impugnarla con evidencia.

## Intentar refutar la hipótesis

Para una petición explícita de prueba formal con un contrato compatible usa `$eng-proof` si está disponible. Identifica archivo, versión, dominio, especificación independiente y perfil soportado antes de comprobarlo. Exige el estado, la consistencia con la fuente y el resultado de la reproducción. Un caso fuera de perfil, una herramienta ausente o una comprobación incompleta queda abierto. Nunca reemplaces la fuente real con una función parecida para certificar el cambio. Mantén las pruebas del consumidor, incluso cuando el contrato se demuestre.

Sigue la entrada desde un consumidor real hasta el efecto. Comprueba qué rutas, permisos, validaciones y dependencias están activos. Busca dónde podría romperse la cadena causal. Distingue la respuesta de los cambios persistidos.

Reproduce el caso mínimo y un control válido variando una sola condición. Comprueba que ambos ejercitan el camino previsto. Descarta errores de montaje, dobles que imponen el resultado y pruebas omitidas. Para atribuir una regresión o validar una corrección compara ambas versiones con la misma entrada y expectativa. Si el proyecto aporta una prueba formal, contrasta sus supuestos y alcance con la implementación evaluada.

**Ejemplo.** Se afirma que enviar `{"id":9}` a `POST /facturas/7/archivar` archiva la 9. Con ambas facturas activas y accesibles, prueba primero el cuerpo con ID 7. Restablece los datos y envía el 9 por la misma ruta. Si solo se archiva la 7 y el enrutador siempre impone ese ID, queda refutada la sustitución en esa ruta. Un estado 200 sin consultar ambas facturas deja el caso abierto.

## Comprobar la entrada original

Si el contrato obliga a rechazar una entrada, repite el caso desde lo que envía el consumidor, antes de cualquier transformación. Busca una entrada inválida que, ya transformada, sea indistinguible de una válida. Comprueba la respuesta y que no hubo efectos. Conserva como control una entrada válida parecida. Por ejemplo, un decodificador permisivo puede ocultar bytes inválidos.

## Ampliar según el caso

Lee solo la guía cuya condición se cumpla.

| Condición | Guía |
|---|---|
| El cambio migra una función o una aplicación, o altera cómo se arranca o distribuye | [Producto entregado](references/producto-entregado.md) |
| Se guarda progreso compartido para varios elementos | [Cobertura de un lote](references/lotes.md) |
| El veredicto depende del motor, el controlador, el esquema, la conversión de datos o el aislamiento | [Persistencia](references/persistencia.md) |

## Emitir un veredicto por causa

Agrupa duplicados y conserva los identificadores originales. Separa las afirmaciones que admitan resultados distintos.

- **Confirmado** cuando una reproducción o una cadena causal completa demuestra la infracción en una ejecución posible.
- **Refutado** cuando la evidencia contradice la predicción o excluye una condición necesaria en el alcance evaluado.
- **Abierto** cuando falta evidencia decisiva. Indica la observación mínima que resolvería la duda. Un intento sin reproducir un fallo intermitente es insuficiente para descartarlo.

Incluye versión, ubicación, comando o recorrido, resultado esperado y observado, impacto y límites. Identifica por separado defectos previos, regresiones y correcciones verificadas.
