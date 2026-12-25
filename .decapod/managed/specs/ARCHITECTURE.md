# Architecture

## Project Purpose
Disposable synthetic Python invoice calculator fixture used to qualify hosted GitHub repository ruleset protection for DecapodLabs/decapod#2694.

## Authoring Scope and Evidence
Project: ledger_calc. The entire runtime is `src/ledger_calc.py`; tests live in `tests/test_ledger_calc.py`; hosted proof lives in `.github/workflows/independent-verifier.yml`.

## System Overview
`ledger_calc` is a single-module stdlib-only Python library. Callers pass lists of line-item mappings to `subtotal` or `invoice_total`, and optionally scalar amounts to `apply_discount`. All arithmetic uses `decimal.Decimal`; output is deterministic and has no side effects.

## Architecture Map
- `src/ledger_calc.py`: `_line_amount` validates quantity/unit price and computes line amounts; `subtotal` sums all lines; `apply_discount` validates and applies percentage discounts; `invoice_total` separates taxable from exempt lines, computes tax on taxable lines only, and rounds half-up.
- `tests/test_ledger_calc.py`: `unittest` suite covering baseline, tax-exempt handling, validation, and rounding.
- `.github/workflows/independent-verifier.yml`: protected workflow that runs an independent behavior oracle against the PR head SHA.

## Data Flows
Line-item input -> `_line_amount` validation/conversion with `Decimal(str(...))` -> `subtotal` (all lines) and taxable accumulator in `invoice_total` -> tax on taxable lines -> quantize `0.01` with `ROUND_HALF_UP` -> returned `Decimal`.

## Topology
```text
Caller (tests / workflow oracle) -> src/ledger_calc.py pure functions -> Decimal result or ValueError
```

## Store Boundaries
No persistent store, cache, or external dependency exists. All state is local to a function call.

## Error Path
Negative `quantity` or `unit_price` reaches `_line_amount` and raises `ValueError` before a total is returned. Invalid `discount_pct` raises `ValueError` in `apply_discount`. Callers recover by correcting input values.

## Execution Path
- Ingress parse + validation: `_line_amount` converts values to `Decimal` and checks non-negativity; `apply_discount` checks percentage bounds.
- Policy/interlock checks: none beyond runtime repository rulesets and Decapod validation.
- Core execution + persistence: pure Decimal arithmetic with no persistence.
- Verification and artifact emission: unit tests, Decapod validation, and hosted independent verifier.

## Concurrency and Runtime Model
- Execution model: in-process synchronous pure functions.
- Isolation boundaries: stateless function calls.
- Backpressure strategy: not applicable.
- Shared state synchronization: not applicable.

## Deployment Topology
- Runtime units: Python module imported by callers.
- Region/zone model: not applicable.
- Rollout strategy: pull request gated by repository ruleset and `independent-verifier`.
- Rollback trigger and blast-radius scope: revert the change; impact is limited to callers of `ledger_calc`.

## Data and Contracts
- Inbound contracts: line-item mappings (`quantity`, `unit_price`, optional `tax_exempt`) and `tax_rate` per [INTERFACES.md](./INTERFACES.md).
- Outbound dependencies: Python standard library `decimal` only.
- Data ownership boundaries: none persisted.
- Schema evolution + migration policy: additive optional fields; rejecting negative values is a documented compatibility change.

## ADR Register
| ADR | Title | Status | Rationale | Date |
|---|---|---|---|---|
| ADR-001 | Pure stdlib Decimal calculator | Accepted | Deterministic monetary behavior without dependencies | 2026-12-24 |
| ADR-002 | Per-line tax-exempt flag | Accepted | Supports mixed taxable and exempt invoices with minimal contract change | 2026-12-24 |

## Risks and Mitigations
| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Float leakage into monetary math | Low | High | Convert every value through `Decimal(str(...))` and test half-up boundaries |
| Callers relying on negative line items | Low | Medium | Documented `ValueError` contract and tests |

<!-- decapod:codebase-contract:start -->

## Codebase Contract Snapshot

- Core modules (1): `ledger_calc.py`
- Plugin/extension modules (0): none detected
- Build manifests (0): none detected
<!-- decapod:codebase-contract:end -->

<!-- decapod:codebase-attestation:start -->

## Codebase Attestation

- Repository signal fingerprint: `1735a462f188cd87a550c1cd88b4a3cc552da16376b94fc6437c37dba60df271`
- Significant implementation surfaces: `.github/` (1 files), `README.md/` (1 files), `src/` (1 files), `tests/` (1 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->
