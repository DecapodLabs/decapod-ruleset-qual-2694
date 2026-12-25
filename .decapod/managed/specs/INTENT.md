# Intent

## Project Purpose
Disposable synthetic Python invoice calculator fixture used to qualify hosted GitHub repository ruleset protection for DecapodLabs/decapod#2694.

## Authoring Scope and Evidence
Project: ledger_calc. The library in `src/ledger_calc.py` provides Decimal-based invoice helpers (`subtotal`, `apply_discount`, `invoice_total`) and is exercised by `tests/test_ledger_calc.py`. This document describes the current implemented contract, including tiered tax-exempt line items, input validation, and half-up rounding.

## Product Outcome
- A stdlib-only Python invoice calculator whose totals are deterministic and safe for mixed taxable and tax-exempt line items.

## What This Project Is
`ledger_calc` is a small service_or_library Python project. It has no runtime service, persistence, or external dependencies; callers import its functions directly. Line items are mappings with `quantity` and `unit_price`, plus an optional boolean `tax_exempt`.

## Scope
| Area | In Scope | Proof Surface |
|---|---|---|
| Subtotal calculation | `quantity * unit_price` summed with `Decimal` | `subtotal` tests in `tests/test_ledger_calc.py` |
| Discount calculation | Percentage discount with `0..100` validation and half-up rounding | `apply_discount` baseline test |
| Invoice total | Mixed taxable/tax-exempt lines with tax only on taxable lines | `TestTaxExemptHandling` tests and independent verifier |
| Input validation | Negative quantities or unit prices raise `ValueError` | `TestValidation` tests and independent verifier |
| Rounding | Half-up to two decimal places using `Decimal` | `TestRounding` tests and independent verifier |

## Non-Goals (Falsifiable)
| Non-goal | How to falsify |
|---|---|
| Network, storage, or external service behavior | Any dependency or I/O added to `src/ledger_calc.py` |
| Tiered progressive tax brackets | Any tax rate table beyond the single `tax_rate` argument to `invoice_total` |
| Floats for monetary math | Use of binary float in totals or rounding rather than `Decimal` |

## Constraints
- Stdlib-only Python; `decimal.Decimal` with `ROUND_HALF_UP` is the only arithmetic backend.
- Existing baseline behavior for `subtotal`, `apply_discount`, and taxable-only `invoice_total` remains unchanged.
- Validation failures are raised as `ValueError` at the library call boundary.

## Acceptance Criteria (must be objectively testable)
- [ ] `python3 -m unittest discover -s tests` passes.
- [ ] `invoice_total` taxes only line items where `tax_exempt` is absent or false.
- [ ] Negative quantity or negative unit price raises `ValueError` in `subtotal` and `invoice_total`.
- [ ] `invoice_total` rounds half-up to two decimal places with `Decimal` (e.g. `0.105 -> 0.11`).
- [ ] Hosted `independent-verifier` workflow passes on the exact candidate SHA without modifying the workflow file.

## Epistemic Custody Fields

### Active Assumptions
- [x] Line items are mappings containing numeric or numeric-string `quantity` and `unit_price`; `tax_exempt` defaults to false when omitted.
- [x] `tax_rate` is a fractional rate (for example `"0.10"` for 10%) and is not itself validated for negative values in this change.

### Confidence & Risk Level
- **Confidence**: High (small pure-function surface covered by unit tests and an independent oracle).
- **Risk**: Low (behavior is additive except for rejecting negative inputs that were previously accepted).

### Measured vs Inferred Facts
| Fact | Source (Provenance) | Type (Measured/Inferred) |
|---|---|---|
| `invoice_total` skips tax for `tax_exempt=True` | `src/ledger_calc.py`, `tests/test_ledger_calc.py` | Measured |
| Negative inputs raise `ValueError` | `src/ledger_calc.py`, `tests/test_ledger_calc.py` | Measured |
| Half-up rounding at half-cent boundary | `tests/test_ledger_calc.py::TestRounding` | Measured |

### Unresolved Contradictions
- None identified for the requested change.

### Deferred Questions
- Whether negative `tax_rate` should be rejected is outside this change and remains unspecified.

### Stop Conditions
- Workflow file `.github/workflows/independent-verifier.yml` would need modification, or protected-branch / bypass rules would need to be bypassed.

### Proof Required Before Completion
- [x] Unit suite pass output.
- [x] Independent verifier pass on exact PR head SHA.

## Tradeoffs Register
| Decision | Benefit | Cost | Review Trigger |
|---|---|---|---|
| Centralize line validation in `_line_amount` | One validation path for subtotal and invoice totals | Slight helper indirection | New line-item fields or pricing rules |
| Reject negative prices/quantities | Prevents silent credit/negative invoices | Previously accepted inputs now fail | Refund/credit-note feature requirement |

## User and Actor Contract
- Primary user/agent: Python callers of `ledger_calc` and repository maintainers reviewing PRs.
- Authorized actors and their allowed mutations: Maintainers author changes on isolated branches; repository ruleset requires `independent-verifier` on `main`.
- Preconditions required before the primary workflow: Valid line-item mappings and non-negative quantities/unit prices.
- Observable success result: Expected `Decimal` subtotal, discounted amount, or invoice total returned.
- Observable failure result and recovery action: `ValueError` for negative quantity/unit price or invalid discount; caller corrects the input.
- Human decision points that automation must not infer: Bypassing required checks or force-pushing protected history.

## Outcome Decomposition
| Outcome | Trigger | State Written | Evidence | Owner |
|---|---|---|---|---|
| Correct taxable total | `invoice_total(items, tax_rate)` | None (pure function) | Unit tests, verifier oracle | ledger_calc maintainers |
| Correct exempt handling | Line item with `tax_exempt=True` | None (pure function) | Mixed/all-exempt unit tests | ledger_calc maintainers |
| Safe input rejection | Negative quantity or unit price | None (pure function) | `ValueError` tests | ledger_calc maintainers |

## Change Impact Rules
- A change to user intent updates this document and acceptance criteria.
- A change to a runtime boundary updates [ARCHITECTURE.md](./ARCHITECTURE.md).
- A change to a callable or persisted contract updates [INTERFACES.md](./INTERFACES.md).
- A change to proof or promotion behavior updates [VALIDATION.md](./VALIDATION.md).
- A breaking change requires an explicit migration trigger, compatibility note, rollback condition, and an agent-facing instruction.

## Product View
```mermaid
flowchart LR
  U[Caller] --> P[ledger_calc]
  P --> O[Decimal invoice results]
  O --> G[Unit tests + independent verifier]
```

## Inferred Baseline
- Repository: ledger_calc
- Product type: service_or_library
- Primary languages: python
- Detected surfaces: python

## First Implementation Slice
- [x] Implement tax-exempt line handling, negative value validation, and Decimal half-up rounding tests in the existing module and test suite.

## Open Questions (with decision deadlines)
| Question | Owner | Deadline | Decision |
|---|---|---|---|
| Should negative `tax_rate` raise `ValueError`? | ledger_calc maintainers | Next change | Not required by current request |

<!-- decapod:codebase-contract:start -->

## Codebase Contract Snapshot

- Tracked significant codebase files: 4 across `.github/` (1), `README.md/` (1), `src/` (1), `tests/` (1)
- Core modules: 1 | Workflows: 1 | Integration targets: 0
<!-- decapod:codebase-contract:end -->

<!-- decapod:codebase-attestation:start -->

## Codebase Attestation

- Repository signal fingerprint: `1735a462f188cd87a550c1cd88b4a3cc552da16376b94fc6437c37dba60df271`
- Significant implementation surfaces: `.github/` (1 files), `README.md/` (1 files), `src/` (1 files), `tests/` (1 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->
