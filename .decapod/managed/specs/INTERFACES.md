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

## Contract Principles
- Prefer explicit input validation and deterministic `Decimal` outputs.
- Every failure maps to a documented `ValueError` message.
- Public functions are pure and idempotent.

## Generated Contract Depth
The callable contract is fully described in `Public API Contracts`; storage, idempotency keys, and network retries are not applicable because the library is stateless.

## API / RPC Contracts
| Interface | Method | Request Schema | Response Schema | Errors | Idempotency |
|---|---|---|---|---|---|
| `ledger_calc.subtotal` | Python call | Iterable of line-item mappings | `Decimal` | `ValueError` on negative quantity/price | Pure |
| `ledger_calc.apply_discount` | Python call | `amount`, `discount_pct` in 0..100 | `Decimal` | `ValueError` on invalid percentage | Pure |
| `ledger_calc.invoice_total` | Python call | Line items plus `tax_rate` | `Decimal` | `ValueError` on negative quantity/price | Pure |

## Event Consumers
Not applicable: no events or message consumers exist.

## Outbound Dependencies
| Dependency | Purpose | SLA | Timeout | Circuit-Breaker |
|---|---|---|---|---|
| Python standard library `decimal` | Exact decimal arithmetic and half-up rounding | In-process | None | Not applicable |

## Inbound Contracts
- API / RPC entrypoints: Python functions in `src/ledger_calc.py`.
- CLI surfaces: none.
- Event/webhook consumers: none.
- Repository-detected surfaces: python.

## Data Ownership
- Source-of-truth tables/collections: none; all values are caller-owned in-memory objects.
- Cross-boundary read models: none.
- Consistency expectations: deterministic pure function results.

## Error Taxonomy Example (service_or_library)
```python
class ApiError(Exception):
    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")
```

`ledger_calc` uses standard `ValueError` rather than this illustrative service error class because it is an in-process library.

## Timeout Budget
| Hop | Budget (ms) | Notes |
|---|---|---|
| Caller -> library | In-process | No network or timeout budget |

## Interface Versioning
- Version strategy: repository snapshot; no package version is declared.
- Backward-compatibility guarantees: non-negative baseline calls keep existing results.
- Deprecation window and removal policy: not applicable; negative line items now raise `ValueError` by explicit requirement.

## CLI and Machine-Readable Contract
| Surface | Invocation/Shape | Reads | Writes | Output Stability | Proof |
|---|---|---|---|---|---|
| Python import | `from ledger_calc import subtotal, apply_discount, invoice_total` | Caller arguments | None | Stable `Decimal` results | Unit tests and independent verifier |

## Observability Contract
- Correlation/request identity: not applicable to pure functions.
- Structured fields required on success: `Decimal` return value.
- Structured fields required on failure: `ValueError` message identifying invalid field.
- Audit events for sensitive mutations: none; no mutations exist.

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
