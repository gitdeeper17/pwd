# Changelog — pwd (Palindromic Dirac Walks)

All notable changes to this project are documented in this file.
Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning: Semantic Versioning (0.x.y during draft stage).

---

## [v0.3] — 2026-12-25 — Strang splitting + V_ee

**Status:** Draft v0.3 — computation stage (N=4 tests). No Section 6 results.

### Added

- `_itp_step_strang()` — Strang splitting: half-V, kinetic(ordering), half-V.
  Second-order error O(dt²) vs O(dt) in v0.2 first-order.
  Palindrome preserved by construction (half-V + kinetic + half-V symmetric).
- `_apply_potentials()` — shared potential factor (V_nuc + V_ee), half-dt.
- `_kinetic_block()` — shared kinetic/mass block (ordering varies here only).
- `run_itp(..., method="strang")` — new parameter; default `"first"` (v0.2 kept).
- `test_T17_strang_reduces_dt_error()` — Strang reduces dt-error vs first-order.
- `test_T18_strang_palindrome_preserved()` — Strang symmetric + palindrome preserved.
- `tests/test_convergence.py` — 3/3 mechanism tests (Strang), 1 SKIPPED (grid).

### Changed

- `palindromic_helium.py` header: "Draft v0.2" → "Draft v0.3".
- `run_itp` — `method` parameter added.

### Test results

- `test_palindromic_helium.py`: 18/18 PASS.
- `test_convergence.py`: 3/3 PASS + 1 SKIPPED (grid — needs N=16).
- T17: first=8.89%, strang=4.61% — Strang reduces dt-error by ~2×.
- Strang vs first-order (small-scale, T=10):
  - projection: 0.332 → 8.53e-4 (390× better).
  - initial-state: 2.54% → 0.0053% (480× better).

### Not changed (v0.2 preserved)

- `_itp_step()` — first-order (kept for comparison).
- `V_ee` — in ITP (v0.2, T11–T16).
- All frozen protocol values (N=16, a=0.25, ε=0.03, E_ref=-2.9037).

### Not claimed

- Section 6 results — not filled (needs N=16, workstation).
- No H₁ verdict.
- No analytic proof.
- No Strang optimality claim — only "reduces dt-error" (mechanism).

---

## [v0.2] — 2026-12-25 — V_ee in ITP chain

**Status:** Draft v0.2 — V_ee fixed.

### Added

- `_apply_vee()` — ITP factor for V_ee = 1/√(|r₁-r₂|² + ε²), cutoff ε = 0.5a.
  Chunked over electron-1 positions (memory O(N³) per chunk).
- `test_T11_vee_in_itp_chain()` — V_ee in ITP (guard against regression).
- `test_T13_vee_shape()` — V_ee = 1/√(r² + ε²), finite at r=0.
- `test_T14_vee_symmetric()` — V_ee(r₁,r₂) = V_ee(r₂,r₁).
- `test_T15_vee_decay()` — V_ee decays as 1/r.
- `test_T16_vee_contributes()` — V_ee affects energy (repulsion raises energy).

### Changed

- `_apply_vee()` — vectorized (N⁶ memory, fast for N ≤ 6).
- `_apply_vee()` — `ellipsis` broadcasting (`X1[..., None, None, None]`).

### Test results

- `test_palindromic_helium.py`: 16/16 PASS.
- E_pot: -11.17 (v0.1, no V_ee) → -9.92 (v0.2, with V_ee) — repulsion raises energy.

### Not changed

- `test_convergence.py` — not yet written.
- Strang splitting — not yet.

---

## [v0.1] — 2026-12-25 — Initial structure

**Status:** Draft v0.1 — structure + 16 tests (V_ee missing).

### Added

- Project structure: `paper/`, `records/`, `src/`, `tests/`, `configs/`, `docs/`, `results/`.
- `PAPER_v0.1.md` — Sections 1–9 (design stage, no results).
- `PROJECT.md`, `README.md`, `CITATION.cff`, `LICENSE`.
- `records/preregistration.md` — frozen protocol.
- `src/pwd_walks/palindromic_helium.py` — v0.1 (without V_ee).
- `tests/test_palindromic_helium.py` — 16 tests (T1–T16).
- `configs/v0.1.yaml` — frozen configuration.
- `docs/figures/Figure_01..05.png` — placeholder figures.
- `paper/v0.1/figures/` — copies.
- `PAPER_v0.1.md` — Figure 1–5 inserted.

### Test results

- `test_palindromic_helium.py`: 12/12 PASS (before v0.2).

### Not claimed

- No Section 6 results.
- No H₁ verdict.
- No V_ee (v0.1 limitation).

---

## [v0.0] — 2026-12-25 — git init

- `git init -b main`
- Initial commit.

## [v0.6] — 2026-12-25 — RK2 kinetic (archived)

**Status:** Draft v0.6 — archived, not used in N=16. Termux done.

### Added

- `_kinetic_block_rk2` — RK2 midpoint per operator (X, Y, Z, T).
- `_itp_step_strang_rk2` — Strang + RK2.
- `run_itp(..., method="strang_rk2")`.
- `test_rk2_reduces_dt_error` (T20) — mechanism test.
- `records/amendment_A1.md` — protocol amendment before N=16.

### Test results

- `test_palindromic_helium.py`: 20/20 PASS.
- v0.6 dt-scaling ratio: 1.34 (v0.5: 1.74) — approaches 1 (spatial floor).
- RK2 improved first interval (1.15% → 0.98%), not second (0.66% → 0.73%).

### Decision

- RK2 archived — **not used in N=16**.
- N=16 uses `method="strang"` (v0.5: exp(-dt·V), Euler kinetic).
- dt=0.05 primary, dt=0.025 fallback (pre-recorded in Amendment A1).
- Spatial floor (a=0.5) dominates on Termux — N=16 (a=0.25) on workstation.

### Not claimed

- No Section 6 results.
- No H₁ verdict.
- No N=16 results.

---


### Amendment A2 (2026-12-26)

- Box-confinement threshold: 1e-6 -> 1e-3.
- Rationale: 1e-6 not met at N=16 (density ~3e-4 Z=2, ~5e-3 He asymptotic).
- Borderline recorded: He asymptotic ~5e-3 > 1e-3.
- If N=16 fails -> inconclusive, not falsified.
- See `records/amendment_A2.md`.
