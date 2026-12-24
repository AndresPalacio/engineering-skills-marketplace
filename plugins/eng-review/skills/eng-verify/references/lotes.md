# Comprobar la cobertura de un lote

Si se guarda progreso para varios elementos, identifica la unidad que debe quedar cubierta antes de avanzar. Traza por clave lo solicitado, recibido, confirmado y pendiente. Un lote no vacío con filas válidas puede estar incompleto. Un recuento idéntico puede esconder una sustitución.

1. Compara una entrega completa con otra que omita solo una clave esperada y conserve las demás. Comprueba si esa ausencia está permitida, por ejemplo por calendario o por tratarse de una actualización incremental. Busca reintentos por clave o una cola de pendientes.
2. Con progreso previo, observa el estado publicado y el límite confirmado después de la entrega parcial. Haz que el dato omitido esté disponible al reanudar. Calcula el intervalo de la próxima petición, incluido cualquier solapamiento. Elige un dato fuera del solapamiento si el contrato exige recuperarlo. Comprueba si todavía se solicita y si el consumidor lo recibe.
3. Sin progreso previo, falla en el primer intento y reanuda tras una pausa mayor que la ventana habitual. Compara con el mismo fallo tras un éxito. Si el inicio se recalcula desde la fecha de regreso, señala qué intervalo concreto quedó atrás y si se había prometido recuperarlo.

Distingue una pérdida demostrada, un retraso que el sistema corrige y una garantía sin especificar. No exijas que cada elemento tenga datos en cada período sin respaldo del contrato.
