# Casos que amplían la revisión

Aplica solo los apartados que correspondan al cambio.

## Función retirada, renombrada u opcional

Al retirar, renombrar o volver opcional una función, verifica cómo se descubre y qué recibe quien actualiza. Revisa incluso las descripciones y los requisitos fuera del diff. Si el encargo cubre la entrega publicada, compara una copia local de la ficha, si se aporta, con el paquete entregado. Marca lo inaccesible como pendiente. Una referencia histórica o una dependencia interna puede seguir siendo correcta.

## Varias entradas o varios procesos que escriben

Si una regla pública cubre varias entradas, comprueba el camino que evita el validador común. Cuando haya varios procesos que escriban el mismo dato, intercala una escritura de otro origen entre dos ejecuciones. Comprueba qué versión alimenta el siguiente efecto y si tiene derecho a producirlo.

## Operación que depende de una lista

Antes del dictamen, reconstruye por separado lo que exige el contrato y lo que procesa el sistema. Usa las fuentes de cada lado. Si se aplica alguno de estos casos, compruébalo aunque el ejemplo principal funcione.

- **Opciones anunciadas.** Si la guía remite a un catálogo para configurar una operación, compara sus miembros con los que acepta la configuración y con los que llegan al efecto final. Sigue una opción de la diferencia y otra que funcione. Revisa restricciones, alias y otros caminos antes de afirmar que la guía promete demasiado. Distingue lo que se puede consultar de lo que puede usar cada operación.
- **Lotes con progreso compartido.** Prueba una respuesta exitosa, no vacía, que omita un miembro esperado. Sigue su identidad desde el origen hasta lo guardado y la siguiente petición. Comprueba si el avance global deja el dato fuera del reintento. Contrasta el primer ciclo y la reanudación [con y sin progreso previo](../../eng-verify/references/lotes.md).
- **Orden y paginación.** Si se garantiza orden o paginación, compara la secuencia completa de varias páginas con una referencia independiente.

Para cada caso aplicable, conserva la diferencia concreta o el control que la descarta. Si se desconoce qué elementos son obligatorios, separa el efecto observable de la duda de contrato. Explicita en el informe cualquier comparación decisiva pendiente.
