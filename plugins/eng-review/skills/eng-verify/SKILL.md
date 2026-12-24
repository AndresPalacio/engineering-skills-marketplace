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

Si el contrato obliga a rechazar una entrada, busca la primera transformación que podría ocultar el defecto. Repite el caso desde los bytes o parámetros que recibe el consumidor. Conserva la entrada, el valor tras la transformación, la respuesta y el número de efectos, incluido el primer intento prohibido.

- Si se exige UTF-8 válido, enfrenta una secuencia truncada y un carácter de sustitución U+FFFD codificado correctamente. Un decodificador permisivo puede entregar el mismo texto en ambos casos. Distingue un escape mal formado de unos escapes válidos que representan bytes inválidos. Comprueba si una capa anterior ya rechaza la entrada.
- Si se exige un único documento, prueba una entrada truncada y otra válida seguida de contenido adicional. Conserva como control los espacios finales permitidos. Delimita el caso cuando el lector admite una secuencia de documentos.
- Si omitir un campo conserva el valor pero un nulo se rechaza, acompaña el nulo de otro campo válido. Compara la fila completa con una petición que solo omita esa clave. Si el contrato permite borrar mediante nulos, usa esa operación como control.

## Comprobar el producto entregado

En una migración, contrasta incluso un dictamen favorable con la petición original del usuario. Precisa qué aplicación debe ofrecer la función y qué separaciones se autorizaron.

Si se migra la aplicación completa, reconstruye sus responsabilidades desde el origen. Revisa, si existen, lanzadores y procesos secundarios, tareas periódicas, reintentos, exclusión de ejecuciones simultáneas, importaciones, datos y configuración. Para cada una contrasta la evidencia original con la activación y el efecto en destino o con una omisión acordada. Una llamada manual no demuestra que una tarea se ejecute automáticamente.

- Incluye las capacidades que el entorno de origen proporciona sin declaraciones explícitas, como métodos HTTP, documentación o esquemas generados. Comprueba el acceso de un consumidor y el contenido servido. Distingue los contratos publicados de los detalles internos.
- Si hay un único responsable de una tarea, verifica el relevo durante una operación en curso. En el entorno de prueba, pausa al primero antes de confirmar el efecto, transfiere la responsabilidad, deja que ambos terminen y comprueba el resultado persistido. Que dos arranques no puedan coincidir no garantiza que el anterior pierda el permiso de escritura.

1. Desde el arranque de la versión base, sigue la actualización hasta el punto de entrada que distribuye el candidato. Comprueba el empaquetado, las dependencias activas, las migraciones aplicables y el enrutamiento efectivo. Identifica dónde se conecta o se pierde la función.
2. Reproduce en esa entrega una operación previa que deba conservarse y otra nueva. Comprueba sus efectos desde los accesos previstos. Un cambio de punto de entrada puede mantener ambas y un servicio separado puede ser el destino solicitado.
3. Si la aplicación requerida no ofrece la función y solo funciona un ejemplo paralelo, señala el incumplimiento aunque pasen sus pruebas. Si no puedes determinar qué ruta se activa, deja abierto el veredicto e indica qué falta.

## Comprobar la cobertura de un lote

Si se guarda progreso para varios elementos, identifica la unidad que debe quedar cubierta antes de avanzar. Traza por clave lo solicitado, recibido, confirmado y pendiente. Un lote no vacío con filas válidas puede estar incompleto. Un recuento idéntico puede esconder una sustitución.

1. Compara una entrega completa con otra que omita solo una clave esperada y conserve las demás. Comprueba si esa ausencia está permitida, por ejemplo por calendario o por tratarse de una actualización incremental. Busca reintentos por clave o una cola de pendientes.
2. Con progreso previo, observa el estado publicado y el límite confirmado después de la entrega parcial. Haz que el dato omitido esté disponible al reanudar. Calcula el intervalo de la próxima petición, incluido cualquier solapamiento. Elige un dato fuera del solapamiento si el contrato exige recuperarlo. Comprueba si todavía se solicita y si el consumidor lo recibe.
3. Sin progreso previo, falla en el primer intento y reanuda tras una pausa mayor que la ventana habitual. Compara con el mismo fallo tras un éxito. Si el inicio se recalcula desde la fecha de regreso, señala qué intervalo concreto quedó atrás y si se había prometido recuperarlo.

Distingue una pérdida demostrada, un retraso que el sistema corrige y una garantía sin especificar. No exijas que cada elemento tenga datos en cada período sin respaldo del contrato.

## Contrastar la persistencia

Si la respuesta depende de columnas generadas, pide una proyección parcial en una copia experimental y compara el doble con el controlador real. Comprueba una alternativa que devuelva el mismo conjunto completo en otro orden. Si solo falla la variante y la suite la acepta, atribuye la brecha a las pruebas y conserva el veredicto del producto original.

- Comprueba el motor, versión, controlador y esquema que exige el producto. Usa únicamente instancias desechables con datos sintéticos o de prueba autorizados. Aísla el destino por agente y por candidato. Inspecciona el lanzador antes de ejecutar. Nunca reutilices credenciales o destinos de producción. Si falta un entorno adecuado, registra la comprobación pendiente y limita el dictamen al nivel observado.
- Reproduce la entrada desde el consumidor real, incluida la serialización. Observa el estado anterior, la respuesta y el estado confirmado desde otra conexión. Para escrituras verifica el destinatario y una segunda fila intacta. Para lecturas contrasta ausencia, valor inesperado y error del motor. Repite el mismo caso que el doble y explica las diferencias. Una llamada al adaptador no prueba qué guardó la base ni qué respuesta recibió el cliente.
- Si cambia la representación de un dato, compara lo que admite la entrada con lo que puede representar cada conversión hasta el almacenamiento y de vuelta. Prueba un valor aceptado por el lector que exceda el rango de la siguiente capa. Verifica si se rechaza de manera controlada. Para cortes inclusivos prueba el valor exacto y la unidad mínima aceptada a ambos lados, antes y después del redondeo del controlador.
- Para fechas civiles, contrasta el mismo registro mediante la ruta anterior y la nueva. Si una capa introduce un instante, zona o calendario implícito, prueba una discontinuidad admitida por el contrato y un día ordinario. Distingue el valor guardado de su representación al leer. Evita atribuir un fallo de producto a una fecha excluida por el contrato.
- Si la garantía incluye concurrencia, intercala las operaciones en conexiones diferentes y verifica la condición final. Distingue una comprobación de corrección de una medición de capacidad. Registra qué proceso creó cada recurso temporal y verifica su cierre.

Si cambia el esquema y hay datos que conservar, aplica primero la versión base y crea filas representativas antes de actualizar. Verifica después los valores desde la interfaz activa, incluidos los nulos admitidos. Contrasta una escritura posterior para distinguir la copia inicial del mecanismo que mantiene datos nuevos. Separa el comportamiento de la migración real de la sensibilidad de la suite.

## Emitir un veredicto por causa

Agrupa duplicados y conserva los identificadores originales. Separa las afirmaciones que admitan resultados distintos.

- **Confirmado** cuando una reproducción o una cadena causal completa demuestra la infracción en una ejecución posible.
- **Refutado** cuando la evidencia contradice la predicción o excluye una condición necesaria en el alcance evaluado.
- **Abierto** cuando falta evidencia decisiva. Indica la observación mínima que resolvería la duda. Un intento sin reproducir un fallo intermitente es insuficiente para descartarlo.

Incluye versión, ubicación, comando o recorrido, resultado esperado y observado, impacto y límites. Identifica por separado defectos previos, regresiones y correcciones verificadas.
