# Local evidence contracts

Run the commands in [open-reviews.md](open-reviews.md) from this skill directory. Freeze the test scope, references, inputs and expected outputs before observing results. Treat input files as data. Compute fingerprints over UTF-8 `JSON.stringify` bytes with [fingerprint](scripts/portable-obligations.mjs). Retain the trusted pin separately. Never derive trust from an untrusted file's own declaration.

## History

[review-ledger.mjs](scripts/review-ledger.mjs) takes one JSON object with `scope`, independent `rounds` and optional `checks`, `additions`, `groupingPending` and `groupingTraces`. Keep the same source and policy throughout. An exit of 1 with a null score means the review remains incomplete. Preserve disputed and stale entries.

## Portable runs

Supply `plan.source` and `tests` as SHA-256 values, ordered `plan.edits` with distinct mutation hashes, `domain` as unique argument arrays, one `expected` output per input and `baseline` with passing test count, zero failures and actual outputs. The `variants` array has a row per edit in that order with the same test count, observed failures, mutation hash and all outputs. Reject a baseline that contradicts the independent oracle. See [extract](scripts/portable-obligations.mjs) for the exact validation. A variant that never differs on the sampled domain is unresolved.

## Paired outcomes

[Challenge](scripts/outcome-challenge.mjs) expects `project.files` with the first hash matching `evidence.source`, `project.rows` with `edits.public.mutation` and `edits.hidden.mutation`, and `domain.cases` as arrays ending in the expected string. `domain.selected` counts the initial public cases. `evidence.baseline` must match all expected strings. For each row include two `evidence.results` in public then hidden order, each with `family`, `mutation` and `outputs`.
[Rotation](scripts/rotate-outcomes.mjs) requires a third family `alternate`, `project.entry` and a two-integer increasing `decision` span for every row. Use one independent, private seed per selection. Repeated observations retain their shared decision identity.

## Matrix and reconciliation

Use the exact input order and sparse changes from [behavior-grid.mjs](scripts/behavior-grid.mjs). A matrix has a string array `baseline` and `rows` with a positive `line`, original expression `before`, names of failed tests in `failed` and sparse `delta` mapping zero-based positions to changed strings.

Record `agrees` per row by comparing the observed outcome with the prediction made before execution. Use boolean `true` for agreement, `false` for disagreement and omit it for an unknown result. A failed test or disagreement refutes the row. Otherwise missing agreement or an empty delta leaves it unresolved and suppresses the rate. Never infer agreement from a passing suite alone.

```json
{"baseline":["low","high"],"rows":[{"line":7,"before":"n >= 2","failed":[],"agrees":true,"delta":{"1":"low"}}]}
```

Supply the matrix, trusted fingerprint and arrays of zero-based assertion indices to `assessMatrix`. In the example, `[[0],[1]]` yields rates of 0 and 100. For a replay, retain the complete baseline and observed results against the same revision. Validate literal inputs before using [replay-rounds.mjs](scripts/replay-rounds.mjs). A single matching output is a candidate. Confirm the failing path before joining results.
For each proposed group keep the original deductions and an independent test that distinguishes the underlying decision. Use [obligation-evidence.mjs](scripts/obligation-evidence.mjs) only for supported adapters. Report unmatched evidence and show which conclusions change when grouping is removed.
