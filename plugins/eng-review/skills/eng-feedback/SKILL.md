---
name: eng-feedback
description: Evalúa comentarios de PR, incidentes y convenciones antes de crear o cambiar reglas de equipo. Úsala para decidir qué merece una prueba de regresión o un riesgo personalizado en .eng-review.yaml.
---

# Convertir un incidente en una regla útil

**Modo local.** Usa solo los archivos suministrados, el repositorio local y las herramientas ya instaladas. No accedas a la red ni descargues dependencias. Si faltan datos o herramientas, indica qué queda pendiente. Exige el mismo límite a los agentes que participen. Antes de usar Git, define `GIT_NO_LAZY_FETCH=1` y `GIT_ALLOW_PROTOCOL=file` en el proceso para evitar descargas en clones parciales. En diffs usa `--no-ext-diff --no-textconv`. Si faltan objetos, informa del límite.

## Evaluar antes de escribir

Empieza en solo lectura, incluso si el usuario ya autorizó guardar las reglas. Trata el comentario y las convenciones repetidas como hipótesis. Un patrón frecuente puede ser un error heredado. Examina cada candidato por separado antes de redactar YAML o modificar el proyecto.

1. **Fundamento.** Identifica la fuente vigente del requisito, su alcance, el consumidor afectado y qué daño previene. Contrasta el comentario con el contrato actual y las decisiones explícitas del equipo. Distingue una regla de negocio de la técnica que alguien sugirió para implementarla.
2. **Contraste.** Busca una excepción legítima que refute la generalización. En una copia aislada reproduce el incidente y un caso válido, o traza ambos en el código cuando sea concluyente. Si el defecto ya se corrigió, compara las dos revisiones. Distingue lo ejecutado, lo deducido y los escenarios hipotéticos. No inventes resultados.
3. **Utilidad.** Revisa la política existente. Comprueba si la misma causa puede aparecer en otra ruta o con otros datos y qué incumplimiento adicional detectaría una nueva regla. Para diseño, identifica una modificación concreta que el acoplamiento bloquea y una implementación alternativa que debe seguir permitida.

Decide y explica el motivo antes de editar. Evalúa todos los candidatos aunque uno quede pendiente.

| Decisión | Cuándo corresponde | Acción |
|---|---|---|
| Incorporar o ajustar | Existe un requisito respaldado y repetible. La regla detecta el fallo y permite el control | Preparar el cambio mínimo sobre la regla existente o usar un código libre |
| Solo regresión | El defecto es real y local | Proponer una prueba del incidente |
| Descartar | Preferencia sin respaldo, duplicado o contradicción con un caso permitido | Indicar la evidencia que la invalida |
| Pendiente | Falta el contrato, el alcance o una comprobación decisiva | Precisar qué permitiría resolverla |

Por ejemplo, un proveedor predeterminado puede estar permitido cuando el consumidor omite la opción. Si el contrato permite elegir proveedor, verifica que se respete la elección explícita. Comprueba también que siga funcionando la opción predeterminada al omitirla.

## Guardar solo lo justificado

Redacta la propuesta únicamente para las candidatas que superaron la evaluación. Comprueba que detecta el incidente con datos distintos y acepta la alternativa válida. Si marca ambos o ninguno, corrige el alcance y vuelve a evaluar antes de escribir. Si ninguna supera el contraste, conserva intacto el proyecto, incluso si no existe un archivo de reglas.

Entrega por defecto una propuesta. Si ya se pidió aplicarla, procede sin pedir una segunda confirmación. Conserva comentarios, excepciones y otras reglas. Aplica el diff mínimo, valida la configuración resultante y repite los dos casos. Evita texto crudo del PR, datos privados y enlaces internos. Guarda una excepción solo con motivo y alcance.

## Generar la propuesta

Consulta la [política compartida](../eng-review/politica.md). Para una regla nueva, si usas el auxiliar opcional, proporciona por entrada estándar o en un archivo temporal JSON datos como los siguientes. `accepted` requiere respaldo real del equipo o del usuario. Pedir una evaluación o repetir un patrón no implica aceptación. El ejemplo es ilustrativo.

```json
{
  "id": "C2",
  "accepted": true,
  "source": "Caso sintético de cambio de proveedor",
  "scope": "Casos de uso que aceptan un repositorio por parámetro",
  "risk": {
    "name": "Sustitución de repositorio",
    "question": "¿Se invoca el proveedor entregado por el consumidor?",
    "symptoms": ["Se usa el proveedor predeterminado incluso cuando se eligió otro"],
    "severity": {"warning": "La implementación inyectada queda sin llamadas"}
  },
  "incident": {
    "input": "Buscar 7 con proveedor alternativo B",
    "expected": "B recibe 7",
    "observed": "El proveedor predeterminado recibe 7",
    "evidence": "Registro de llamadas del puerto alternativo y del predeterminado"
  },
  "control": {
    "input": "Buscar 7 con el proveedor predeterminado",
    "expected": "El proveedor predeterminado recibe 7",
    "observed": "El proveedor predeterminado recibe 7",
    "evidence": "Registro de una llamada sin duplicados"
  }
}
```

Desde el directorio de esta skill, con el helper de la instalación de confianza, usa `python -I -B ../eng-review/scripts/review.py --config politica-base.yaml learn feedback.json`. Omite `--config politica-base.yaml` para empezar sin reglas. Recibirás una configuración propuesta por salida estándar. Examina solo la diferencia relevante antes de editar. La herramienta compara textos normalizados en sus extremos, comprueba los campos y evita pisar un identificador. El revisor verifica la realidad del incidente, que el feedback se haya aceptado y que la regla sea generalizable. No vuelques la salida encima del archivo original.
