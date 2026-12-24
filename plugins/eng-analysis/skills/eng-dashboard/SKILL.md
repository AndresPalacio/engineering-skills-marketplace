---
name: eng-dashboard
description: >
  Resume la salud del código y sus dimensiones pendientes.
  Produce an overall code quality dashboard covering PR, architecture,
  debt and tests using fourteen classic engineering books.
  Do NOT trigger for: codebase tours alone (use eng-audit), infrastructure
  health, uptime, probes, running CI, or single-dimension requests.
metadata:
  opencode/slash: "true"
---

# Engineering Analysis — Health Dashboard

**Modo local.** Usa solo los archivos suministrados, el repositorio local y las herramientas ya instaladas. No accedas a la red ni descargues dependencias. Si faltan datos o herramientas, indica qué queda pendiente. Exige el mismo límite a los agentes que participen. Antes de usar Git, define `GIT_NO_LAZY_FETCH=1` y `GIT_ALLOW_PROTOCOL=file` en el proceso para evitar descargas en clones parciales. En diffs usa `--no-ext-diff --no-textconv`. Si faltan objetos, informa del límite. Consulta la [selección de guía](../_shared/routing.md) si el alcance es ambiguo.

## Setup

Batch health-guide.md and score-ledger.md up to File commands.
For adjudicated capped ledgers start at Step 2. Otherwise include numbered
source, diff status, root config, ../_shared/reading-plan.md and
../_shared/finding-identity.md. Apply config first.

## Process

1. For source requests assess four dimensions independently (Step 1).
2. Finalize a score-free draft against one ledger (Step 2).
3. Verify the delivered bytes against that ledger (Step 3).

**Mode line in report:** `Health Dashboard`
