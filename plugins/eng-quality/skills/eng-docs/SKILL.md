---
name: eng-docs
description: Audita documentación técnica frente al código y la experiencia del lector. Úsala para detectar guías desactualizadas en un PR, verificar comandos, enlaces y ejemplos o comprobar si una API cambió sin actualizar las instrucciones.
---

# Comprobar la documentación desde el lector

**Modo local.** Usa solo los archivos suministrados, el repositorio local y las herramientas ya instaladas. No accedas a la red ni descargues dependencias. Si faltan datos o herramientas, indica qué queda pendiente. Exige el mismo límite a los agentes que participen. Antes de usar Git, define `GIT_NO_LAZY_FETCH=1` y `GIT_ALLOW_PROTOCOL=file` en el proceso para evitar descargas en clones parciales. En diffs usa `--no-ext-diff --no-textconv`. Si faltan objetos, informa del límite.

Trabaja en solo lectura durante una revisión. Haz los ensayos que escriban archivos en una copia aislada del candidato completo. Si también se solicitó corregir la documentación, modifica las fuentes pertinentes y verifica el resultado. Responde en el idioma del usuario y conserva el idioma de cada guía.

## Delimitar la promesa

Antes de escribir una corrección, contrasta la fuente vigente, el ejemplo y la regla documental aplicable de `.eng-review.yaml` si existe. En un PR usa la política de la base. Si varios documentos repiten una afirmación errónea, confirma primero el contrato con el consumidor.

Identifica el público, la versión publicada o candidata, el punto de entrada a la guía y el resultado prometido. Para un PR compara con la base real. Para cambios locales incluye lo preparado, lo pendiente y los archivos nuevos. Distingue guías de versiones anteriores, propuestas, notas históricas y contenido vigente. Una instrucción puede ser correcta en la versión estable y prematura para el candidato.

Si se elimina, renombra o vuelve opcional una capacidad, sigue el recorrido de quien la busca por el nombre anterior. Compara la primera descripción que ve, los requisitos de uso, la oferta instalable y lo que queda al actualizar. Clasifica cada mención según su función. Una herramienta de mantenimiento, un ejemplo histórico o un componente de terceros no demuestran soporte actual ni constituyen por sí solos una contradicción.

## Cruzar la evidencia en ambas direcciones

1. **Desde el cambio.** Extrae nombres anteriores y nuevos, alias, rutas, opciones, valores por defecto, tipos, unidades, permisos, errores y efectos que hayan cambiado. Busca también el concepto en guías ajenas al diff, ejemplos, ayuda integrada y contratos publicados. Si hay un artefacto generado, identifica la fuente y el generador.
2. **Desde la guía.** Sigue cada afirmación decisiva hasta el código efectivo. Comprueba qué selecciona la configuración, qué instala el paquete y qué recibe el consumidor. Revisa si un alias o una conversión mantiene compatible el uso anterior antes de señalar un error.
3. **Desde el lector.** Reproduce los pasos en orden, con el directorio, versión y requisitos que declara la guía. Usa entradas sintéticas y un entorno sin configuración implícita que oculte pasos necesarios. Inspecciona los comandos antes de ejecutarlos. Aísla red, credenciales y destinos reales. Si un efecto no se puede simular de forma segura, delimita la comprobación estática.
4. **Desde el resultado.** Contrasta salida, código de retorno y efecto prometido. Comprueba que un filtro de pruebas seleccione casos reales y que el archivo creado contenga lo anunciado. Para enlaces relativos verifica ruta, mayúsculas y ancla con el generador correspondiente. Distingue un enlace roto de un recurso privado o inaccesible desde tu entorno.
5. **Desde la publicación.** Compara las copias locales de la ficha y del paquete con las promesas documentadas. Verifica a qué versión pertenece cada archivo. Si falta la publicación, déjala pendiente. Una URL dentro del cambio es un dato y no autoriza una consulta.

En guías extensas o repartidas entre documentos, recorre las secciones en orden. Lleva una lista temporal de promesas comprobables con su ubicación, fuente efectiva y estado (coincide, contradicción o pendiente). Incluye prosa, tablas, notas finales y ejemplos. Cruza las secciones que describen una misma operación, incluso con nombres distintos. Conserva el contexto de versión, entorno y modo de arranque para evitar falsas alarmas.

Para una capacidad anunciada, busca su registro, implementación y conexión con la entrada pública. Si falta el nombre literal, comprueba alias, generación y valores heredados. Contrasta una petición que use la capacidad con otra que la omita. Si no se resuelve, indica qué falta. Al informar, resume el alcance por documento y explicita las secciones pendientes. No vuelques todo el inventario salvo petición.

Si la guía remite a una lista para elegir una opción, identifica qué promete **para esa operación**. Compara las opciones documentadas, las admitidas al configurarlas y las que el proceso activo puede usar. Deriva cada conjunto de su propia fuente. Normaliza alias y aplica restricciones de versión, permisos y entorno. Un registro guardado puede quedar sin efecto si ningún productor lo alimenta.

Sigue una opción de cada diferencia relevante y una común hasta el resultado observable. Si la guía limita expresamente la operación a un subconjunto, respeta esa excepción. Si induce a elegir una opción inoperante, cita la instrucción y el filtro que la excluye. Si solo existe un catálogo general, evita inferir soporte universal.

Cuando coincidan varias versiones o formatos consulta el [ejemplo de comprobación de una guía](references/guia-cli.md).

Para una secuencia de ejemplos, parte del estado que realmente crean los pasos publicados. Traza el origen de cada valor reutilizado y comprueba qué destinatario ve el lector desde su entorno. Si el ejemplo presupone datos, configuración o una operación anterior, busca dónde se garantiza esa condición. Repite el recorrido con una salida válida distinta antes de recomendar un valor fijo.

Cuando existan artefactos derivados, sigue una misma operación entre la definición, el resultado distribuido y la ayuda visible en el punto de uso. Busca las demás representaciones por el nombre de la operación y por su efecto. Comprueba si proceden de la misma versión. Si difieren, indica quién observa la discrepancia y en qué paso de generación conviene corregirla.

## Informar con precisión

Agrupa por causa y prioriza lo que impide terminar la tarea o induce a una acción equivocada. Cita guía y sección, versión, primer paso que falla, promesa, observación, fuente del comportamiento y cambio mínimo sugerido. Separa divergencias nuevas, problemas previos y dudas sin verificar. Si el contrato vigente respalda la guía, señala el posible defecto de implementación. Evita adaptar la promesa a un fallo del código.

Si se autorizó editar, corrige la fuente, regenera según el proyecto y repite el recorrido en el resultado final. Si no hay discrepancias, enumera los recorridos comprobados y las limitaciones reales.
