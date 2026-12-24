---
name: eng-design
description: Diseña o evalúa arquitectura de software, límites de módulos, interfaces, patrones y flujos con estado. Úsala para elegir dónde debe vivir una regla, comparar alternativas o revisar si una dependencia nueva se justifica.
---

# Elegir dónde se toma una decisión

**Modo local.** Usa solo los archivos suministrados, el repositorio local y las herramientas ya instaladas. No accedas a la red ni descargues dependencias. Si faltan datos o herramientas, indica qué queda pendiente. Exige el mismo límite a los agentes que participen. Antes de usar Git, define `GIT_NO_LAZY_FETCH=1` y `GIT_ALLOW_PROTOCOL=file` en el proceso para evitar descargas en clones parciales. En diffs usa `--no-ext-diff --no-textconv`. Si faltan objetos, informa del límite.

Entrega una propuesta o evaluación en el idioma del usuario. En tareas de diseño o revisión conserva el proyecto intacto y realiza experimentos en una copia aislada. Distingue los defectos demostrados de las decisiones que aún admiten varias soluciones válidas.

## Reconstruir la operación

Antes de recomendar un patrón, contrasta la decisión con los requisitos y reglas de arquitectura vigentes, incluida `.eng-review.yaml` si existe. En un PR usa la política de la base. Busca una excepción válida y evita convertir en norma una coincidencia entre módulos.

Elige un caso real y traza su recorrido desde el consumidor hasta el efecto y la respuesta. Identifica quién conoce los datos, quién puede modificarlos, qué componente decide y cuál traduce el resultado. Sigue el ensamblaje efectivo de las dependencias, incluidos procesos de fondo y consumidores anteriores. Una interfaz declarada puede quedar fuera del camino de ejecución.

Localiza la garantía que decide la elección. Si dos canales comparten una regla, cambia mentalmente una condición del negocio y enumera los lugares que deberían evolucionar juntos. Si solo comparten una constante por coincidencia, busca un ejemplo de evolución independiente antes de acoplarlos.

## Comparar con los mismos casos

En una auditoría de una arquitectura existente usa `$eng-audit` si está disponible. Contrasta su diagnóstico con el ensamblaje real antes de proponer una migración. En una decisión nueva evalúa alternativas sin atribuir al código actual defectos que solo existirían con una de las propuestas.

Al encontrar un posible ciclo, sigue cada arista hasta volver al origen en una misma configuración, fase y tipo de relación. Una llamada de retorno por una interfaz no demuestra una importación circular. Para comprobar el grafo aportado puedes usar `$eng-health` si está disponible.

Contrasta la modificación local más simple con una alternativa que cambie la responsabilidad o reutilice un límite existente. Evalúa ambas frente al caso normal, una excepción válida y un fallo alcanzable. Incluye compatibilidad, coste de migración y operación, observabilidad y facilidad de prueba cuando puedan cambiar el veredicto.

- **Interfaz o patrón nuevo.** Nombra el consumidor actual y la variación que necesita. Si promete sustituibilidad, sigue qué implementación recibe la operación al inyectar una segunda opción válida. Comprueba los valores capturados al inicio y las dependencias globales.
- **Complejidad.** Cuenta qué decisiones deberá conocer cada llamador tras la extracción. Localiza dónde se duplicaría una política o qué rama podría omitirse. Si hace falta una auditoría más extensa y está disponible, considera `$eng-health` en una copia aislada. Mantén las métricas como indicios.
- **Estado compartido.** Identifica lectura, decisión, escritura, confirmación y respuesta. Sitúa una segunda operación o una interrupción entre los puntos que el sistema realmente permite separar. Verifica qué garantía se mantiene entre réplicas, ante un reinicio y tras una respuesta perdida. Comprueba también que una operación válida pueda terminar.
- **Contrato publicado.** Contrasta lectores antiguos con escritores nuevos y viceversa durante el despliegue previsto. Indica qué dato impediría volver atrás y cómo detectar una transición incompleta.

Para una decisión con varias rutas usa el [ejemplo de evaluación de alternativas](references/decision.md). Si el cambio es local, basta la razón por la que el módulo actual puede proteger la regla.

## Emitir una recomendación

Abre con la elección, la condición que la sostiene y la evidencia que te haría cambiar de opinión. Cita el recorrido y los símbolos que la justifican. Incluye el coste que se acepta, la transición mínima y la prueba que puede refutar la propuesta. Para exigir una corrección identifica una garantía incumplida o una regla vinculante. Si ambas soluciones funcionan, explica qué criterio local inclina la decisión y conserva la opción válida.
