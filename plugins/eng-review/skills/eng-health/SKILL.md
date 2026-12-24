---
name: eng-health
description: Audita salud técnica y prioriza deuda de software en un repositorio o módulo. Evalúa la arquitectura real, la mantenibilidad, los contratos y la capacidad de las pruebas para detectar regresiones. Úsala para una auditoría global o para decidir qué refactorizar primero.
---

# Salud y deuda técnica

**Modo local.** Usa solo los archivos suministrados, el repositorio local y las herramientas ya instaladas. No accedas a la red ni descargues dependencias. Si faltan datos o herramientas, indica qué queda pendiente. Exige el mismo límite a los agentes que participen. Antes de usar Git, define `GIT_NO_LAZY_FETCH=1` y `GIT_ALLOW_PROTOCOL=file` en el proceso para evitar descargas en clones parciales. En diffs usa `--no-ext-diff --no-textconv`. Si faltan objetos, informa del límite.

Trabaja en solo lectura. Delimita versión, consumidores, paquetes incluidos, exclusiones y si se examinó el repositorio completo o una muestra. Usa la [política común](../eng-review/politica.md). Si se solicita una tendencia, compara la misma población y política. Explica cambios de alcance.

Si Engineering Analysis está instalado, usa `$eng-dashboard` para el tablero general, `$eng-debt` para priorizar deuda o `$eng-audit` para rastrear dependencias. Sigue la guía de la modalidad elegida. Conserva su informe finalizado sin reescribirlo, y entrega decisiones de inversión adicionales aparte. No recalcules su nota con `review.py`. Si no hubo ejecución de la herramienta de entrega, identifica la limitación. El análisis siguiente también funciona de forma autónoma.

| Dimensión | Qué demostrar |
|---|---|
| Comportamiento | Contrato y efecto verificables en una ruta central, otra entrada a la misma regla y un fallo recuperable. |
| Arquitectura | Dibuja las dependencias efectivas desde el ensamblaje. Distingue importaciones, decisiones de negocio y llamadas. Para un ciclo demuestra cada arista en la misma configuración y qué impide cambiar. |
| Pruebas | Desde una base verde varía una decisión en una copia. Identifica la aserción que cambia y un control válido. Registra omisiones, coste y fragilidad de los dobles. |
| Evolución y documentación | Sigue un cambio reciente desde un ejemplo de uso. Localiza qué piezas se tienen que modificar a la vez y si reglas o guías duplicadas divergen. |

Para cada dimensión declara hallazgos, revisada sin hallazgos o pendiente con la razón. Si faltan datos decisivos, registra la brecha en `gaps` antes de puntuar. Distingue inventario vacío de inventario desconocido y separa la ausencia de pruebas de la afirmación de que una prueba existente es insuficiente. Si arreglar una causa resuelve dos síntomas, aplica un solo descuento. Si persiste un problema independiente, conserva su evidencia por separado.

Antes de presentar la nota, responde si funciona el recorrido central. Indica qué operación falla, hasta qué efecto llegó y qué evidencia falta para recomendar una entrega. Si un error de entrada oculta pasos posteriores, aísla el siguiente límite en una copia y prueba éxito, ausencia y fallo. Distingue el resultado del producto intacto del obtenido al sustituir una dependencia o saltar una capa. Una llamada observada con un doble no demuestra persistencia.

Si se pide independencia o participaste en los cambios, encarga la auditoría a un agente sin historial cuando esté permitido. Dale la revisión, el alcance, las skills y las restricciones. Reserva las hipótesis y resultados anteriores hasta recibir su informe. Si ya recibiste la auditoría como agente delegado, resuélvela directamente. Declara los límites si solo puedes hacer autorrevisión.

## Comprobar una dependencia

Cuando el diseño esté en discusión, dibuja el recorrido en Mermaid o como lista de aristas con ubicación. Separa las importaciones de las llamadas, el arranque de la ejecución y las configuraciones que no pueden coexistir. Para verificar una arista concreta utiliza opcionalmente `python -I -B ../eng-review/scripts/review.py cycle grafo.json` desde el directorio de esta skill. El programa solo examina las aristas que le entregues.

```json
{"context":"producción, compilación","relation":"import","from":"casos","to":"sql","edges":[["casos","sql"],["sql","facturas"],["facturas","casos"]]}
```

En el ejemplo la vuelta es `casos → sql → facturas → casos`. `cycle: null` significa que no hay camino de vuelta en el grafo aportado para esa arista. Verifica las ubicaciones y demuestra el cambio bloqueado antes de elevar el ciclo a defecto.

## Elegir una inversión

Prioriza el daño observado y la exposición. Usa historial o incidencias locales para distinguir una incomodidad de un coste repetido. Para cada deuda prioritaria indica el próximo cambio que dificulta, una alternativa mínima, coste de adopción y mantenimiento y cómo abandonar la intervención si no funciona. Si hay tiempos verificables, calcula cuántas repeticiones amortizarían el esfuerzo inicial dividiéndolo por el ahorro neto por repetición, redondeando hacia arriba. Si el ahorro es nulo o desconocido, evita inventar un retorno.

Para comparar deudas documentadas, usa opcionalmente `python -I -B ../eng-review/scripts/review.py debt deuda.json`.

```json
{"cause":"duplicación del criterio de corte","evidence":"Dos módulos editados en cada cambio. El último requirió 25 minutos. Estimación de extracción validada con un prototipo.","impact":2,"reach":2,"cost":90,"saving":25,"upkeep":5}
```

Asigna impacto de 1 a 3 según fricción local, retraso recurrente o regresiones frecuentes. Para alcance usa 1 si afecta a un módulo, 2 entre dos y cuatro y 3 desde cinco. Excluye copias generadas. La prioridad es el producto de ambos factores. `cost` es el esfuerzo inicial en minutos, `saving` el ahorro bruto por repetición y `upkeep` su mantenimiento por repetición. El ejemplo da prioridad 4 y amortización en 5 repeticiones. Omite medidas desconocidas. `null` indica falta de evidencia o ausencia de ahorro positivo. Marca explícitamente las estimaciones y comprueba si un supuesto razonable cambiaría el orden.

Entrega las primeras inversiones, sus dependencias, la señal para revisar su prioridad y la prueba que demostraría mejora. Si pidieron una puntuación, usa `report` de la política común con alcance completo. La prioridad de inversión no modifica la gravedad del defecto. Destaca fallos abiertos incluso con puntuación alta.
