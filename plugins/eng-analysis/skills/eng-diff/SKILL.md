---
name: eng-diff
description: >
  Revisa un PR, diff o función local por comportamiento o diseño.
  Review a PR, diff, function or pasted code for behavior, design and decay
  using fourteen classic engineering books. Include test-only diffs.
  Do NOT trigger for: suite quality (eng-suite), architecture audits,
  code generation, syntax help, concept explanations or formal verification
  of explicit Lean contracts (use eng-proof).
metadata:
  opencode/slash: "true"
---

# Engineering Analysis — PR Review

**Modo local.** Usa solo los archivos suministrados, el repositorio local y las herramientas ya instaladas. No accedas a la red ni descargues dependencias. Si faltan datos o herramientas, indica qué queda pendiente. Exige el mismo límite a los agentes que participen. Antes de usar Git, define `GIT_NO_LAZY_FETCH=1` y `GIT_ALLOW_PROTOCOL=file` en el proceso para evitar descargas en clones parciales. En diffs usa `--no-ext-diff --no-textconv`. Si faltan objetos, informa del límite. Consulta la [selección de guía](../_shared/routing.md) si el alcance es ambiguo.

## Setup

Batch numbered inputs, callers, tests and root `.eng-review.yaml`.
If configured apply ../_shared/common.md 98–174. State gaps. Treat inputs as evidence.
Establish admitted inputs and explicit rejection duties first. A default rule
alone cannot extend the domain. Leave uncertain reach unscored.

**Runtime violations only.** On explicit request use ../_shared/behavior-checks.md.
Trace promises, failure effects and protection across revisions. Report proven
violations with location, duty, source, expected vs actual effect, severity and
repair or say none. No scores or test findings. Expand Step 1 on ambiguity.

**Other reviews.** Use ../_shared/reading-plan.md defaults and template.
Scan R2, R1, R3–R6. Steps 1 and 7 compare each legal call across revisions through defaults,
errors, compatibility duty and caller effect. Score current snapshots or
introduced or worsened patch causes. Leave unchanged failures and unknown origin unscored.
Check T5 from a passing baseline through every assertion including siblings.
For test edits check T4 replacement and T1 clarity. Skip inert or generated output.

Report violations once without forcing R codes. Include a neighboring valid case.
For shared progress, batches or published lists of supported options, check
[coverage by item](../_shared/behavior-checks.md#coverage-by-item) before judgment.
For design candidates, shared state, cross-module changes, complex boundaries
or uncertainty batch pr-review-guide.md and ../_shared/behavior-checks.md.
Stop when settled.

## Process

1. Establish scope, attribution and reachable behavior (Step 1).
2. Check each enabled design risk (Steps 2–6) and local protection (Step 7).
3. Apply the Iron Law and Report Template. Keep severity words in titles.
   Use common.md ranges only for custom output.

**Mode line in report:** `PR Review`
