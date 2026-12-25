# Validation

## Project Purpose
Disposable synthetic Python invoice calculator fixture used to qualify hosted GitHub repository ruleset protection for DecapodLabs/decapod#2694.

## Authoring Scope and Evidence
Project: ledger_calc. Local proof is `python3 -m unittest discover -s tests`; repository governance proof is `decapod validate`; hosted proof is `.github/workflows/independent-verifier.yml` on pull requests to `main`.

## Validation Harness
- **Automated Tests**: `tests/test_ledger_calc.py` covers baseline behavior plus tax-exempt mixed/all-exempt lines, missing `tax_exempt` defaults, negative quantity/price rejection, and `Decimal` half-up rounding.
- **Independent Oracle**: `.github/workflows/independent-verifier.yml` runs a separate Python oracle against `src/ledger_calc.py` and verifies the workflow file was not modified relative to `origin/main`.
- **Governance**: `decapod validate` checks required repository contract, reviewed sources, and configured unit command.

## Evidence Matrix
| Claim | Required Check | Expected Result | Artifact/Log | Blocking |
|---|---|---|---|---|
| Baseline behavior unchanged | Baseline unit tests and oracle assertions | pass | test output | yes |
| Tax-exempt items excluded from tax | `TestTaxExemptHandling` and oracle cases | pass | test output | yes |
| Negative quantity/unit price rejected | `TestValidation` and oracle cases | `ValueError` raised | test output | yes |
| Half-up 2-decimal rounding | `TestRounding` and oracle case `0.10 * 1.05` | `Decimal("0.11")` | test output | yes |
| Protected workflow unchanged | Workflow diff check vs `origin/main` | no diff | hosted verifier log | yes |

## Test Selection and Proof Depth
- Changed arithmetic and validation require focused unit tests covering valid, exempt, invalid, and boundary rounding cases; all are present in `tests/test_ledger_calc.py`.
- If a required check cannot run, record it as unavailable with the reason and do not promote the change as fully proven.

## Validation Receipt Contract
- Validation receipts identify the exact candidate SHA, command, status, and artifact path.
- Generated fingerprints and manifests corroborate the receipt but do not replace authored living-spec changes.

## Proof Surfaces
- `python3 -m unittest discover -s tests`
- `decapod validate`
- Hosted GitHub Actions check `independent-verifier`

## Blocking Gates
| Gate | Command | Evidence |
|---|---|---|
| Repository readiness | `decapod validate` | Validation report |
| Unit tests | configured `python3.9 -m unittest discover -s tests` | Test output |
| Independent hosted verifier | GitHub Actions `independent-verifier` | PR check run |
| Docs/specs current | authored spec diff + `specs.refresh` | PR diff |

## Coverage Checklist
- [x] Unit tests cover baseline and critical new branches.
- [x] Failure-path tests cover negative inputs.
- [x] Specs updated for changed behavior.

## Validation Philosophy
> Validation is a release gate, not documentation theater.

## Generated Spec Refresh Gates
Run `decapod rpc --op specs.refresh` after authored spec or source updates and before validation; preserve authored prose and only refresh generated attestation blocks and `.decapod/managed/.manifest.json`.

## Stale Specification Recovery
If validation reports `OUT_OF_SYNC_SPECS` or `STALE_SPECS_FINGERPRINT`, run `decapod rpc --op specs.refresh`, inspect the refreshed artifacts, and rerun `decapod validate`.

## Release-Bound Agent Entrypoint Integrity
Generated agent entrypoints are release-bound projections of the installed Decapod binary; do not edit their release markers or fingerprints manually.

## Prompt Safety Gate
Run `decapod eval --stdin --format json` against the complete incoming prompt before repository reads or tool actions; proceed only on `status: allow`.

## Validation Decision Tree
```mermaid
flowchart TD
  S[Start] --> W{Workspace valid?}
  W -->|No| F1[Fail: workspace gate]
  W -->|Yes| T{Tests pass?}
  T -->|No| F2[Fail: test gate]
  T -->|Yes| V[Run decapod validate]
  V --> P{All blocking gates pass?}
  P -->|No| F4[Fail: promotion blocked]
  P -->|Yes| E[Emit promotion evidence]
```

## Promotion Flow
```mermaid
flowchart LR
  A[Plan] --> B[Implement]
  B --> C[Test]
  C --> D[Validate]
  D --> E[Assemble Evidence]
  E --> F[Promote]
```

## Promotion Gates
A change is promotable only when the exact candidate commit has passed configured unit tests, `decapod validate`, and hosted `independent-verifier` on the PR head SHA.

## Warning Gates
| Gate | Trigger | Follow-up SLA |
|---|---|---|
| Unpushed branch | Workspace branch has unpushed commits | Push branch before PR readiness |
| Risk map missing | No risk map artifact recorded | Document residual risk in PR summary |

## Evidence Artifacts
| Artifact | Path | Required For |
|---|---|---|
| Unit test output | Local command / CI log | Promotion |
| Validation report | `.decapod/managed/artifacts/provenance/*` | Current-run diagnostics; not a tracked promotion record |
| Hosted verifier check | GitHub Actions `independent-verifier` | PR readiness |
| Authored specs | `.decapod/managed/specs/*.md` | Promotion |

## Regression Guardrails
- Baseline references: existing `TestLedgerCalcBaseline` tests and verifier baseline assertions.
- Rollback criteria: revert the change if baseline behavior or independent verifier regresses.
- Statistical thresholds: not applicable to deterministic arithmetic.

## Bounded Execution
| Operation | Timeout | Failure Mode |
|---|---|---|
| Validation | 30s configured bound | timeout or lock |
| Unit test suite | 120s configured execution timeout | non-zero exit |
| Integration suite | Not applicable | none configured |

<!-- decapod:codebase-contract:start -->

## Codebase Contract Snapshot

- CI workflows (1): `.github/workflows/independent-verifier.yml`
- Integration test targets (0): none detected
<!-- decapod:codebase-contract:end -->

<!-- decapod:codebase-attestation:start -->

## Codebase Attestation

- Repository signal fingerprint: `1735a462f188cd87a550c1cd88b4a3cc552da16376b94fc6437c37dba60df271`
- Significant implementation surfaces: `.github/` (1 files), `README.md/` (1 files), `src/` (1 files), `tests/` (1 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->
