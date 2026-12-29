# Palindromic Dirac Walks (pwd) — Repository Inventory

**Project:** Palindromic Dirac Walks (pwd)
**Version:** v0.7c.1 — documentation correction release
**Status:** v0.7c verification closed; P1 deferred
**Date:** 2026-12-29
**Zenodo version DOI (v0.7c):** [10.5281/zenodo.25630199](https://doi.org/10.5281/zenodo.25630199)
**Zenodo concept DOI (all versions):** [10.5281/zenodo.25630198](https://doi.org/10.5281/zenodo.25630198)
**Figshare DOI (v0.7c):** [10.6084/m9.figshare.35497960](https://doi.org/10.6084/m9.figshare.35497960)

---

## Branch status

| Branch | Commit | Status |
|---|---|---|
| `main` | `d1bb23a` | v0.7c merged |
| `v0.7b` | `7b88d79` | execution — closed |
| `v0.7c` | `3a3f78a` | verification — closed (tag `v0.7c` → `d1bb23a`) |
| `v0.7d-docs` | `6ffd4f3` | documentation correction (v0.7c.1) |
| **P1 full run** | — | deferred — not started |

---

## Version history

| Version | Date | Status | DOI |
|---|---|---|---|
| v0.7c.1 | 2026-12-29 | Documentation correction release | — |
| v0.7c | 2026-12-26 | Verification closed — P1 deferred | Zenodo [10.5281/zenodo.25630199](https://doi.org/10.5281/zenodo.25630199) (concept: [10.5281/zenodo.25630198](https://doi.org/10.5281/zenodo.25630198)) · Figshare [10.6084/m9.figshare.35497960](https://doi.org/10.6084/m9.figshare.35497960) |
| v0.7b | 2026-12-26 | Execution closed — chunk=1 default | — |
| v0.7 | 2026-12-26 | Energy, analysis, unitary, delta-state test | — |
| v0.6 | 2026-12-25 | Frozen reference — design stage | Zenodo (superseded by v0.7c; concept [10.5281/zenodo.25630198](https://doi.org/10.5281/zenodo.25630198)) |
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
- **Scientific verification commit:** `f633046` (Gate 6–7 PASS recorded).
- **Closure record created at:** `8d232b5` (`records/v0.7c_freeze.md`).
- **Published closure reference:** `5ed6dbd` (in `v0.7c_freeze.md`, following `921acb1`).
- **v0.7c branch HEAD:** `3a3f78a`. Tag `v0.7c` → `d1bb23a` (merge to `main`).
- P1 full run deferred.

---

## Key files

| Path | Description |
|---|---|
| `README.md` | Project overview, status, verification, execution |
| `CHANGELOG.md` | Version history (v0.1–v0.7c.1) |
| `records/v0.7c_freeze.md` | Official v0.7c closure |
| `records/v0.7c_publication.md` | Publication record (v0.7c + v0.7c.1) |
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
| `scripts/make_zenodo_zip.sh` | Zenodo archive build script |
| `tests/test_palindromic_helium.py` | 20/20 tests |
| `tests/test_convergence.py` | 3/3 + 1 skipped |
| `tests/test_chunked_equivalence.py` | 80/80 equivalence (N=4, 6) |
| `tests/original_impl.py` | Frozen v0.7 snapshot |
| `tests/oracle_n16.py` | Independent oracle (chunk=2) |
| `tests/test_oracle_n16.py` | 32/32 Gate 0–5 (N=4, 6) |
| `tests/test_oracle_n16_gate67.py` | Gate 6–7 (N=16) |
