# Elegir el análisis local

Selecciona la guía por la pregunta. Si el usuario indicó una skill concreta, sigue esa selección. Antes de evaluar, lee la guía y los recursos que pida según el alcance.

| Qué quiere saber el usuario | Guía local |
|---|---|
| Si el cambio, PR o función rompe un contrato o degrada el diseño, incluso si el diff solo toca pruebas | [$eng-diff](../eng-diff/SKILL.md) |
| Si la suite detecta fallos, es legible o resulta frágil, incluso si hay código de producción como contexto | [$eng-suite](../eng-suite/SKILL.md) |
| Cómo se conectan los módulos, qué ciclos existen o dónde se cruza un límite | [$eng-audit](../eng-audit/SKILL.md) |
| Qué deuda abordar primero según alcance, coste repetido y amortización | [$eng-debt](../eng-debt/SKILL.md) |
| Cómo se combinan los resultados de revisión, arquitectura, deuda y pruebas | [$eng-dashboard](../eng-dashboard/SKILL.md) |
| Si un contrato explícito admite prueba formal o contraejemplo certificado | [$eng-proof](../eng-proof/SKILL.md) |

Explicar sintaxis, implementar una función o crear pruebas desde cero son tareas distintas. Evita iniciar una auditoría por el simple hecho de que hay código. Si piden dos evaluaciones, conserva el alcance de cada una y agrupa los hallazgos por causa.

## Activación por lenguaje natural

Codex puede elegir la skill por la descripción. Para fijar una preferencia en un proyecto se puede incorporar este fragmento a sus instrucciones. El plugin deja ese archivo bajo control del usuario.

```text
Para revisar cambios de comportamiento, contratos o diseño, usa $eng-diff.
Cuando la pregunta principal sea la eficacia de las pruebas existentes, usa $eng-suite.
Lee la guía seleccionada y sus referencias locales antes de emitir el dictamen.
Limita la evidencia al proyecto, las herramientas locales y el material proporcionado.
```

## Reproducción

Usa revisiones que ya existan en la copia local. Trabaja en una copia temporal si hay que ejecutar código. Anota el comando, versión, entrada, resultado y control válido. Si falta la base o un recurso, indica el límite. No descargues datos ni conviertas una comprobación incompleta en un aprobado.

Para una prueba formal, sigue la [guía de perfiles](../eng-proof/verify-guide.md). El verificador está en [scripts/run.mjs](../eng-proof/scripts/run.mjs). Ejecuta solo un perfil compatible, con Node, Python y un Lean ya instalado. No invoques gestores que intenten descargar herramientas. Conserva el estado y la evidencia de reproducción. Para pruebas del paquete, desde la raíz del marketplace ejecuta `python -I -B tests/test_eng_analysis.py`.
