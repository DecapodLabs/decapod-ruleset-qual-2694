# Semantics

## Project Purpose
Disposable synthetic Python invoice calculator fixture used to qualify hosted GitHub repository ruleset protection for DecapodLabs/decapod#2694.

## Authoring Scope and Evidence
Project: ledger_calc. Product state consists only of pure function inputs and outputs in `src/ledger_calc.py`; there is no persistent or event-sourced state.

## State Machines
Not applicable: `ledger_calc` exposes stateless pure functions. The observable transition is input line items -> validated `Decimal` line amounts -> subtotal/tax/total output in `invoice_total`.

## Invariants
| Invariant | Scope | Implementation Source | Proof or Gap |
|---|---|---|---|
| Line amounts are non-negative | Every item in `subtotal` and `invoice_total` | `_line_amount` in `src/ledger_calc.py` | `TestValidation` |
| Taxable base excludes `tax_exempt=True` items | `invoice_total` | `invoice_total` tax accumulation loop | `TestTaxExemptHandling` |
| Monetary totals round half-up to 2 decimals | `invoice_total`, `apply_discount` | `Decimal.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)` | `TestRounding`, baseline discount test |

## Event Sourcing Schema
Not applicable: no event store exists.

## Replay Semantics
Not applicable: pure function evaluation is deterministic from its arguments; integer/string inputs converted through `Decimal(str(...))`.

## Error Code Semantics
- `ValueError` with message `quantity must be non-negative` for negative quantities.
- `ValueError` with message `unit_price must be non-negative` for negative unit prices.
- `ValueError` with message `discount_pct must be between 0 and 100` for invalid discount percentages.

## Domain Rules
- Line amount is `quantity * unit_price` computed with `Decimal`.
- Missing `tax_exempt` defaults to taxable (`False`); `tax_exempt=True` removes that line from the tax base only.
- Tax is computed as `taxable_subtotal * tax_rate`; total is `all_lines_subtotal + tax`.
- Negative quantities and negative unit prices are rejected before any arithmetic result is returned.

## Idempotency Contracts
| Operation | Idempotency Key | Duplicate Behavior |
|---|---|---|
| `subtotal`, `apply_discount`, `invoice_total` | None (pure functions) | Recomputing with identical arguments returns identical `Decimal` values |

## Determinism and Replay Boundary
- Inputs included: item quantities, unit prices, `tax_exempt` flags, and `tax_rate` values.
- Inputs excluded: wall clock, randomness, locale, external state.
- Ordering: addition order follows input order; Decimal arithmetic is exact for the tested inputs.
- Proof: unit tests and independent workflow oracle assert exact `Decimal` outputs.

## Backward-Compatibility Semantics
- Existing non-negative inputs without `tax_exempt` preserve previous outputs.
- Callers passing negative quantities or unit prices now receive `ValueError`; no migration is required because those inputs represented invalid invoices.

## Language Note
- Primary language inferred: python

## Transition Contract
| Current State | Trigger | Preconditions | State Mutation | Emitted Evidence | Next State |
|---|---|---|---|---|---|
| Caller input | `invoice_total` invoked | Line items valid and non-negative | None (pure) | Returned `Decimal` total | Complete |
| Caller input | Invalid negative line item | None | None (pure) | `ValueError` raised | Rejected |

## Invariant Violation Response
- Checked before returning any line arithmetic: negative quantity/unit price raises `ValueError`.
- No persistence exists, so no post-persistence invariant check is needed.
- Failed calls are rejected, not retried; caller corrects input.

<!-- decapod:codebase-contract:start -->

## Codebase Contract Snapshot

- State/schema/migration modules (0): none detected
<!-- decapod:codebase-contract:end -->

<!-- decapod:codebase-attestation:start -->

## Codebase Attestation

- Repository signal fingerprint: `1735a462f188cd87a550c1cd88b4a3cc552da16376b94fc6437c37dba60df271`
- Significant implementation surfaces: `.github/` (1 files), `README.md/` (1 files), `src/` (1 files), `tests/` (1 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->
