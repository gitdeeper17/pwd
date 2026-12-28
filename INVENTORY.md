# Palindromic Dirac Walks (pwd) — Repository Inventory

**Project:** Palindromic Dirac Walks (pwd)
**Version:** v0.7c — verification closed
**Status:** CLOSED — P1 deferred (2026-12-26)
**Date:** 2026-12-26
**DOI (latest archived release):** [10.5281/zenodo.25630199](https://doi.org/10.5281/zenodo.25630199)

---

## Branch status

| Branch | Commit | Status |
|---|---|---|
| `main` | `2f021ea` | v0.7 — closed |
| `v0.7b` | `7b88d79` | execution — closed |
| `v0.7c` | `7d2b742` | verification — closed |
| **P1 full run** | — | deferred — not started |

---

## Version history

| Version | Date | Status | DOI |
|---|---|---|---|
| v0.7c | 2026-12-26 | Verification closed — P1 deferred | — |
| v0.7b | 2026-12-26 | Execution closed — chunk=1 default | — |
| v0.7 | 2026-12-26 | Energy, analysis, unitary, delta-state test | — |
| v0.6 | 2026-12-25 | Frozen reference — design stage | [10.5281/zenodo.25630199](https://doi.org/10.5281/zenodo.25630199) |
| v0.5 | 2026-12-25 | `exp(-dt·V)` potentials | — |
| v0.4 | 2026-12-25 | Total energy | — |
| v0.3 | 2026-12-25 | Strang splitting | — |
| v0.2 | 2026-12-25 | V_ee in ITP | — |
| v0.1 | 2026-12-25 | Initial structure + 16 tests | — |

---

## Verification (v0.7c)

Gate 0–7 PASS:
- Gate 0–5: 32/32 tests (N=4, 6).
- Gate 6–7: N=16, max_abs=0.0, rel_l2=0.0, seeds 600/700.
- Oracle chunk=2 vs v0.7b chunk=1.
- Verification branch closed at `7d2b742`.
- P1 full run deferred.

---

## Key files

| Path | Description |
|---|---|
| `README.md` | Project overview, status, verification, execution |
| `CHANGELOG.md` | Version history (v0.1–v0.7c) |
| `records/v0.7c_freeze.md` | Official v0.7c closure |
| `records/n16_equivalence_gate.md` | Gate 0–7 detailed record |
| `records/v0.7b_execution_gate.md` | N=16 one-step execution gate |
| `records/v0.6_audit.md` | A6, A7, A2, A3, corrections |
| `records/amendment_A1.md` | `method=strang`, dt fallback |
| `records/amendment_A2.md` | Box-confinement revocation |
| `src/pwd_walks/palindromic_helium.py` | Main implementation |
| `src/pwd_walks/energy.py` | `energy_total`, `energy_comparison` |
| `src/pwd_walks/analysis.py` | S1/S2, box, restart, Table 4/5 |
| `src/pwd_walks/unitary_step.py` | U(Π) for S1 |
| `src/pwd_walks/protocol.py` | Frozen protocol |
| `scripts/run_n16.py` | N=16 runner (workstation-only) |
| `tests/test_palindromic_helium.py` | 20/20 tests |
| `tests/test_convergence.py` | 3/3 + 1 skipped |
| `tests/test_chunked_equivalence.py` | 80/80 equivalence (N=4, 6) |
| `tests/original_impl.py` | Frozen v0.7 snapshot |
| `tests/oracle_n16.py` | Independent oracle (chunk=2) |
| `tests/test_oracle_n16.py` | 32/32 Gate 0–5 (N=4, 6) |
| `tests/test_oracle_n16_gate67.py` | Gate 6–7 (N=16) |
