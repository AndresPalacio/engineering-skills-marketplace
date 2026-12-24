---
name: eng-plan
description: Convierte una petición, incidencia o lista de pendientes en un plan de ingeniería verificable. Úsala para definir alcance, criterios de aceptación, dependencias y orden de entrega antes de implementar o para revisar un plan existente.
---

# Preparar un plan que se pueda comprobar

**Modo local.** Usa solo los archivos suministrados, el repositorio local y las herramientas ya instaladas. No accedas a la red ni descargues dependencias. Si faltan datos o herramientas, indica qué queda pendiente. Exige el mismo límite a los agentes que participen. Antes de usar Git, define `GIT_NO_LAZY_FETCH=1` y `GIT_ALLOW_PROTOCOL=file` en el proceso para evitar descargas en clones parciales. En diffs usa `--no-ext-diff --no-textconv`. Si faltan objetos, informa del límite.

Entrega el plan en el idioma del usuario. Si solo se pidió planificar, conserva el proyecto intacto y presenta el resultado en la conversación. Si se pidió guardar el plan, usa el formato y la ubicación acordados o la convención local. Cuando también se solicitó implementar, continúa con lo que ya se pueda resolver.

## Averiguar qué falta

1. Localiza la petición original, el consumidor afectado y la referencia de partida. Si hay código, sigue una entrada representativa hasta la salida y el efecto persistente. Comprueba qué parte ya funciona, cuál llega al usuario y qué queda sin conectar. Cita rutas y símbolos reales. Para un proyecto nuevo, distingue nombres propuestos de elementos existentes.
2. Lee las instrucciones aplicables, el comando de verificación del módulo y un cambio comparable. Busca decisiones, incidentes y soluciones previas por concepto y por nombres antiguos. Reutiliza una lección solo si se mantiene la condición que causó el fallo. Explicita qué diferencia invalida un precedente.
3. Separa el resultado exigido de la técnica sugerida. Si dos fuentes discrepan, construye una entrada para la que prometan respuestas distintas. Deja explícito un supuesto reversible y avanza. Pregunta solo si la respuesta cambia una decisión necesaria que la evidencia disponible no resuelve.

Si existe `.eng-review.yaml`, identifica qué reglas afectan realmente al cambio y contrástalas con el contrato vigente. En un PR toma la política de la base y evalúa las modificaciones por separado. Convierte las reglas pertinentes en criterios del plan. No eleves una práctica repetida a requisito por su frecuencia.

## Hacer observable el éxito

Conserva los identificadores existentes. Para varias obligaciones enlaza cada requisito con su fuente, una garantía y el caso que la pondría en duda. Distingue lo que jamás debe pasar de lo que sí debe conseguir un usuario legítimo. Incluye un resultado correcto que una solución excesivamente restrictiva rompería. Para una refactorización identifica primero las conductas que han de permanecer idénticas.

Para una migración, cita qué pide el usuario sobre la aplicación de destino y qué implica para su arquitectura. Identifica cómo arranca la versión de partida y cómo llegará el consumidor a una operación previa y otra nueva tras actualizar. Si se autorizó separar un servicio, planifica la comprobación en los destinos acordados.

Si se migra una aplicación completa, enumera sus responsabilidades con evidencia del origen. Incluye, cuando existan, lanzadores y procesos secundarios, tareas periódicas, reintentos, exclusión de ejecuciones simultáneas, importaciones, datos y configuración. Incluye los contratos públicos que aporta el entorno automáticamente. Si una tarea requiere exclusión, contempla el relevo con trabajo en curso. Para cada responsabilidad indica cómo se activará y verificará en destino o qué omisión se acordó.

Si la regla cruza canales, cubre también tareas programadas, reintentos y lectores antiguos cuando existan. Si hay una elección de arquitectura pendiente, compara una solución local y otra que mueva la decisión con los mismos casos. Puedes usar `$eng-design` si está disponible.

## Ordenar el trabajo por resultados

- Empieza por la incertidumbre que podría invalidar el diseño. Formula la observación que permitiría continuar o cambiar de dirección.
- Organiza cada paso para que produzca una conducta comprobable. Identifica el consumidor, el punto donde se aplicará la regla, las dependencias previas y la verificación concreta. Marca como paralelas solo tareas que puedan avanzar sin competir por los mismos cambios o contratos aún abiertos.
- Si cambia un formato o hay versiones que convivirán, explica el orden de compatibilidad, la señal de fallo y hasta cuándo es viable volver atrás. Distingue revertir código de recuperar datos ya modificados.
- Relee el plan desde la posición de un consumidor omitido. Elimina trabajo sin requisito o riesgo que lo justifique. Comprueba que cada obligación tenga una prueba y que cada paso cambie alguna conclusión verificable.

Para cambios con varias rutas consulta el [ejemplo de plan por escenarios](references/plan-por-escenarios.md). Una corrección local puede caber en un párrafo.

## Entregar o retomar

Abre con el resultado buscado y el límite del encargo. Incluye la secuencia, los criterios de cierre, los supuestos materiales y los comandos conocidos. Marca las pruebas propuestas como pendientes. En una replanificación contrasta el plan anterior con el estado actual y conserva evidencia todavía válida. Indica qué pasos cambian y por qué. Si se pidió ejecutar y está disponible `$eng-develop`, pásale el plan y las decisiones vigentes sin reiniciar el análisis.
