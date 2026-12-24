---
name: eng-debt
description: >
  Prioriza deuda técnica y calcula la amortización de mejoras.
  Assess tech debt and prioritize recurring maintenance and refactoring
  costs using fourteen classic engineering books.
  Do NOT trigger for: architecture mapping alone (use eng-audit),
  infrastructure health, probes or single-function refactoring.
metadata:
  opencode/slash: "true"
---

# Engineering Analysis — Tech Debt Assessment

**Modo local.** Usa solo los archivos suministrados, el repositorio local y las herramientas ya instaladas. No accedas a la red ni descargues dependencias. Si faltan datos o herramientas, indica qué queda pendiente. Exige el mismo límite a los agentes que participen. Antes de usar Git, define `GIT_NO_LAZY_FETCH=1` y `GIT_ALLOW_PROTOCOL=file` en el proceso para evitar descargas en clones parciales. En diffs usa `--no-ext-diff --no-textconv`. Si faltan objetos, informa del límite. Consulta la [selección de guía](../_shared/routing.md) si el alcance es ambiguo.

## Setup

Batch numbered source, contracts, root config, ../_shared/reading-plan.md,
debt-guide.md and ../_shared/finding-identity.md lines 1–7. Apply config
first. Read full identity rules for history or changed evidence.

For disputed ranges call `debtEstimate({pain, spread, setup, saved, upkeep})`
from `../_shared/checks.mjs` when Node is permitted. Supply each factor as 1–3 or [low, high].
Use measured integer units for setup and per-repeat gross savings and upkeep.
Omit unknowns. Read priority as inclusive bounds and breakEven as whole repeats.
Null means unknown. Do not order overlapping ranges by payback.

## Process

1. Trace burdens across R1–R6 and merge duplicate causes (Step 1).
2. Estimate Pain × Spread and classify intent (Steps 2–3).
3. Order repayments by prerequisites and evidence (Step 4).
4. Use reading-plan.md defaults plus the Debt Summary Table.

**Mode line in report:** `Tech Debt Assessment`
