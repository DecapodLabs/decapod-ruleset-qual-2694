# Interfaces

## Project Purpose
Disposable synthetic Python invoice calculator fixture used to qualify hosted GitHub repository ruleset protection for DecapodLabs/decapod#2694.

## Authoring Scope and Evidence
Project: ledger_calc. The public interface is the Python module `src/ledger_calc.py`, imported directly by tests and the independent workflow oracle. There is no network, CLI, or persisted interface.

## Public API Contracts
| Interface | Signature | Request Schema | Response Schema | Errors | Idempotency |
|---|---|---|---|---|---|
| `subtotal` | `subtotal(items)` | Iterable of mappings with non-negative `quantity`, `unit_price` | `Decimal` sum of `quantity * unit_price` | `ValueError` if quantity or unit price is negative | Pure; same input yields same output |
| `apply_discount` | `apply_discount(amount, discount_pct)` | Numeric or numeric string amount; percentage 0..100 | `Decimal` rounded half-up to 2 places | `ValueError` if `discount_pct` is outside 0..100 | Pure |
| `invoice_total` | `invoice_total(items, tax_rate)` | Line items with optional `tax_exempt` boolean; fractional `tax_rate` | `Decimal` total rounded half-up to 2 places | `ValueError` if any quantity or unit price is negative | Pure |

## Tax-Exempt Semantics
- An item is taxable unless `item.get("tax_exempt", False)` is truthy.
- `subtotal(items)` sums all line amounts regardless of exemption.
- `invoice_total(items, tax_rate)` adds tax only to the sum of non-exempt line amounts; exempt amounts are included in the total but not the tax base.
- The final total is quantized with `Decimal("0.01")` and `ROUND_HALF_UP`.

## Failure Semantics
| Failure Class | Trigger | Client Contract |
|---|---|---|
| Invalid line item | `quantity < 0` or `unit_price < 0` | Raises `ValueError` before returning a total |
| Invalid discount | `discount_pct < 0` or `discount_pct > 100` | Raises `ValueError` |

## Compatibility Matrix
| Contract | Current Version | Consumers | Additive Changes | Breaking Changes | Migration Trigger |
|---|---|---|---|---|---|
| Python module functions | 0.1 (repository snapshot) | `tests/test_ledger_calc.py`, `.github/workflows/independent-verifier.yml` | Optional `tax_exempt` field, validation errors | Rejecting negative line items | Any caller relying on negative values must validate or migrate |

## Interface Change Review
- [x] The owner and source of truth (`src/ledger_calc.py`) are named for every changed field.
- [x] Error behavior for negative line-item values is explicit.
- [x] Backward compatibility note is published: existing non-negative calls keep their results; negative inputs now raise `ValueError`.

<!-- decapod:codebase-contract:start -->

## Codebase Contract Snapshot

- CLI/RPC/protocol surfaces (0): none detected
- Manifest authority path: `.decapod/managed/.manifest.json`
<!-- decapod:codebase-contract:end -->

<!-- decapod:codebase-attestation:start -->

## Codebase Attestation

- Repository signal fingerprint: `1735a462f188cd87a550c1cd88b4a3cc552da16376b94fc6437c37dba60df271`
- Significant implementation surfaces: `.github/` (1 files), `README.md/` (1 files), `src/` (1 files), `tests/` (1 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->
