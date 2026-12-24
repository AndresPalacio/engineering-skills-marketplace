# Engineering Skills para Codex

Marketplace local con cuatro plugins y quince skills para planificar, desarrollar, revisar y verificar cambios. Incluye las seis modalidades de análisis y las nueve skills de ingeniería. Las guías, los scripts y las plantillas están en esta carpeta.

## Instalar desde esta carpeta

Abre una terminal en la raíz del marketplace. Registra la ruta local e instala los plugins que quieras usar. `eng-analysis` activa las seis modalidades de análisis incluidas en esta carpeta. `eng-review` coordina la revisión de contratos, documentación y verificación independiente.

```sh
codex plugin marketplace add .
codex plugin add eng-analysis@engineering-skills
codex plugin add eng-review@engineering-skills
codex plugin add eng-build@engineering-skills
codex plugin add eng-quality@engineering-skills
codex plugin list --marketplace engineering-skills --json
```

Comprueba la ruta con `codex plugin marketplace list`. Si el nombre ya está registrado en otro origen, elige un perfil de Codex separado para esta copia. Conserva esta carpeta y abre una sesión nueva después de instalar.

Si actualizas una instalación anterior, revisa las invocaciones guardadas en tus instrucciones. La política del proyecto se lee de `.eng-review.yaml` y el historial de `.eng-review-history.json`. La instalación deja intactos los archivos anteriores. Para usar un ejecutable de Lean fuera del PATH, define `ENG_LEAN_BIN`.

## Seleccionar el análisis

Pide «revisa el cambio de mi rama» para evaluar el comportamiento o «comprueba qué escaparía a las pruebas» para evaluar la suite. La elección automática depende de Codex. Puedes fijar la selección con el nombre de la skill o incorporar el [fragmento opcional de instrucciones](plugins/eng-analysis/skills/_shared/routing.md) a tu proyecto. La instalación deja intacto `AGENTS.md`.

Para pedir el análisis técnico directamente, invoca la skill por nombre en una sesión nueva. Las guías técnicas están en inglés e incluyen comprobaciones adaptadas para este catálogo. Puedes pedir la respuesta en español.

> $eng-diff Revisa en español el diff de mi rama frente a main. Lee la guía y las referencias aplicables. Distingue los defectos introducidos de los preexistentes. Trabaja en solo lectura.

| Skill | Cuándo usarla |
|---|---|
| [`$eng-diff`](plugins/eng-analysis/skills/eng-diff/SKILL.md) | Revisar comportamiento y diseño de un PR, diff o función. También admite una revisión limitada a incumplimientos en ejecución. |
| [`$eng-audit`](plugins/eng-analysis/skills/eng-audit/SKILL.md) | Entender un sistema y rastrear dependencias, límites y ciclos entre módulos. |
| [`$eng-debt`](plugins/eng-analysis/skills/eng-debt/SKILL.md) | Priorizar deuda técnica por coste recurrente, alcance y amortización. |
| [`$eng-suite`](plugins/eng-analysis/skills/eng-suite/SKILL.md) | Detectar pruebas frágiles y construir cambios defectuosos que podrían sobrevivir a la suite. |
| [`$eng-dashboard`](plugins/eng-analysis/skills/eng-dashboard/SKILL.md) | Combinar revisión, arquitectura, deuda y pruebas en un tablero que distingue lo evaluado de lo pendiente. |
| [`$eng-proof`](plugins/eng-analysis/skills/eng-proof/SKILL.md) | Solicitar una prueba formal de un contrato compatible. El resultado puede ser una prueba, un contraejemplo o un caso sin verificar. |

El paquete incluye las referencias a catorce libros, los criterios de riesgo, los scripts y las plantillas. Los [formatos de pruebas](plugins/eng-analysis/skills/eng-suite/evidence.md) y el [protocolo de verificación](plugins/eng-analysis/skills/eng-proof/replay.md) se consultan en esta misma copia.

## Skills propias

Si instalas `eng-analysis` y `eng-review`, `$eng-review` usa `$eng-diff` para el análisis técnico del cambio y añade la revisión de contratos y documentación. Agrupa los hallazgos por causa y evita penalizar dos veces el mismo defecto. El flujo de desarrollo pide revisar el cambio antes de cerrarlo. Las skills propias también funcionan de forma independiente.

| Plugin | Skill | Para qué sirve |
|---|---|---|
| eng-review | [`$eng-review`](plugins/eng-review/skills/eng-review/SKILL.md) | Revisar un PR, un commit o cambios locales. Elegir especialistas por riesgo y contrastar sus conclusiones. |
| eng-review | [`$eng-verify`](plugins/eng-review/skills/eng-verify/SKILL.md) | Intentar refutar un hallazgo y volver a comprobar descartes importantes. |
| eng-review | [`$eng-feedback`](plugins/eng-review/skills/eng-feedback/SKILL.md) | Convertir feedback aceptado en reglas y regresiones con un control válido. |
| eng-review | [`$eng-health`](plugins/eng-review/skills/eng-health/SKILL.md) | Auditar un módulo y priorizar deuda según el coste de cambiarlo. |
| eng-build | [`$eng-plan`](plugins/eng-build/skills/eng-plan/SKILL.md) | Identificar requisitos, garantías observables y alternativas antes de implementar. |
| eng-build | [`$eng-develop`](plugins/eng-build/skills/eng-develop/SKILL.md) | Reproducir, desarrollar, revisar, corregir y verificar el estado final. |
| eng-quality | [`$eng-design`](plugins/eng-quality/skills/eng-design/SKILL.md) | Comparar decisiones de arquitectura con los mismos casos y sustituir dependencias. |
| eng-quality | [`$eng-docs`](plugins/eng-quality/skills/eng-docs/SKILL.md) | Contrastar documentación, ejemplos y código en ambos sentidos. |
| eng-quality | [`$eng-test`](plugins/eng-quality/skills/eng-test/SKILL.md) | Demostrar qué fallo escapa a las pruebas y qué alternativa válida deben aceptar. |

## Ejemplos para pegar en Codex

**Preparar un PR**

> $eng-review Revisa mi rama frente a main con un subagente sin historial. Dime si la integrarías, qué lo impide y cómo verificar cada corrección. Solo lectura, sin publicar.

**Revisar contra la base de datos**

> $eng-review Revisa el PR y pide a un agente distinto que contraste las conclusiones con $eng-verify. Usa una base de pruebas desechable por agente. Contrasta el resultado por HTTP, el estado persistido y los controles válidos. Si un doble y el motor difieren, explica qué observó cada uno. No uses datos ni credenciales de producción.

**Implementar y corregir**

> Usa $eng-develop para resolver el incidente descrito. Antes de editar, identifica el comportamiento esperado y las reglas que se aplican. Reproduce el fallo y comprueba un caso que debe seguir funcionando. Pide una revisión independiente, corrige los defectos confirmados y repite las comprobaciones antes de cerrar.

**Iterar con tres agentes por ronda**

> $eng-develop Implementa el cambio solicitado. En cada ronda usa agentes nuevos sin historial para crear el cambio, revisarlo con $eng-review y comprobar las conclusiones con $eng-verify. Registra el primer dictamen antes del contraste. Corrige lo confirmado y repite hasta resolverlo o agotar dos rondas de corrección. No publiques.

**Aprender del equipo**

> Usa $eng-feedback para evaluar los comentarios de mi PR antes de escribir reglas. Busca el requisito y una excepción válida. Decide si cada comentario justifica una regla del equipo, una prueba local o un descarte. Si falta evidencia, deja la decisión pendiente. Muéstrame la propuesta sin aplicarla.

## Cómo se toma una decisión en Engineering Skills

Si pides una revisión independiente o el agente implementó el cambio, el coordinador solicita una primera lectura completa en un contexto sin historial, cuando el entorno lo permite. Envía el requisito y el cambio sin pistas sobre defectos. Conserva el primer resultado y separa lo descubierto después al comprobarlo. El contexto nuevo puede compartir el sistema de archivos. Mantén las notas de evaluación fuera de la copia revisada. Si falta delegación, el informe indica que hubo autorrevisión.

En una migración, las skills de desarrollo y revisión siguen la actualización desde la aplicación de partida. Comprueban una operación previa y otra nueva en el producto entregado. Las pruebas de un ejemplo independiente no demuestran integración. Si pediste un servicio separado, comprueban cada operación en el destino acordado. Al migrar una aplicación completa también revisan qué activa los procesos secundarios y si conservan su comportamiento.

En guías extensas, la revisión contrasta las promesas por sección con lo que recibe el lector. Si una operación remite a un catálogo, comprueba qué opciones se pueden configurar y cuáles producen el efecto anunciado. En lotes con progreso compartido sigue los elementos omitidos hasta el siguiente intento. Cuando cambia el esquema, comprueba la lectura de datos anteriores a la actualización.

Para revisar el proyecto completo, pide a `$eng-health` una auditoría de la rama principal. El informe distingue los fallos que impiden completar una operación de la puntuación de arquitectura, deuda y pruebas.

La revisión se hace en solo lectura. El ciclo de desarrollo se activa al pedir implementación. Incluye por defecto hasta dos rondas de corrección después de la revisión inicial y se detiene antes si se resuelve el objetivo o no aparece evidencia nueva. El marketplace no publica comentarios, cambia permisos ni integra PR por sí mismo.

## Reglas propias

`eng-analysis` y el [coordinador](plugins/eng-review/skills/eng-review/politica.md) comparten las categorías de diseño `R1–R6`, pruebas `T1–T6` y riesgos propios `C1`, `C2` y siguientes. `B1` y `D1` son categorías adicionales del coordinador para comportamiento y documentación. Si quieres que ambos evalúen una regla, usa un código `C` seguido de un número en `.eng-review.yaml` en la raíz del proyecto.

Antes de programar, comprueba qué reglas afectan al cambio. Ante un PR usa la política de la base y evalúa cualquier modificación de los filtros por separado. Una práctica repetida puede ser un error heredado. Antes de guardar una regla, `$eng-feedback` pide un requisito respaldado, un incidente y una alternativa válida. Si la sugerencia no supera la evaluación, deja el archivo intacto. El equipo decide qué incorporar. La skill no guarda conversaciones ni modifica el catálogo para aprender.

La [configuración de ejemplo](plugins/eng-analysis/.eng-review.example.yaml) explica los filtros, la severidad y la puntuación. En una [sesión interactiva](plugins/eng-analysis/skills/_shared/common.md#post-report-triage-optional), `eng-analysis` permite aceptar, descartar o aplazar hallazgos. Una excepción necesita una razón. `expires` es opcional y determina cuándo vuelve a evaluarse el riesgo. El [historial](plugins/eng-analysis/skills/_shared/common.md#history-tracking) en `.eng-review-history.json` solo se escribe con autorización después de una evaluación completa, fuera de CI y del modo de solo lectura.

## Alcance local

Elige un repositorio ya disponible, con la base y los cambios que deban compararse. Puedes aportar el texto de un PR, un parche y evidencias de ejecución. Si falta un dato, la revisión debe identificar el límite. Una URL por sí sola no aporta el diff.

Las skills indican trabajar sin consultar servicios externos. Para clones parciales evita que Git descargue objetos ausentes mediante `GIT_NO_LAZY_FETCH=1` y `GIT_ALLOW_PROTOCOL=file`. Antes de ejecutar herramientas del proyecto, comprueba sus scripts y usa un entorno desechable sin red para código no confiable. Estas instrucciones no bloquean el tráfico del sistema ni cambian el servicio de inferencia de Codex.

La revisión estática usa los archivos incluidos. Algunos análisis requieren herramientas ya instaladas en el equipo. La [guía de validación](tests/README.md) detalla los requisitos, las pruebas de integridad y los controles de ejecución.

## Origen y licencia

`eng-analysis` es una adaptación de brooks-lint, de hyhmrright (`hyhmrright/brooks-lint` en GitHub), publicado con licencia MIT. Los demás plugins son una capa propia sobre ese motor.

Licencia: [MIT](LICENSE), con los avisos de copyright de ambos proyectos.
