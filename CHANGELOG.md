# Changelog — pwd (Palindromic Dirac Walks)

All notable changes to this project are documented in this file.
Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning: Semantic Versioning (0.x.y during draft stage).

---
## [v0.7c] — Publication (2026-12-25)

**Zenodo version DOI:** [10.5281/zenodo.25630199](https://doi.org/10.5281/zenodo.25630199)
**Zenodo concept DOI:** [10.5281/zenodo.25630198](https://doi.org/10.5281/zenodo.25630198)
**Figshare DOI:** [10.6084/m9.figshare.35497960](https://doi.org/10.6084/m9.figshare.35497960)

**Status:** PUBLISHED on Zenodo and Figshare.

### Publication provenance

| Commit | Role |
|---|---|
| `f633046` | Scientific verification / closure basis — Gate 6–7 PASS recorded |
| `8d232b5` | Creation of `records/v0.7c_freeze.md` (initially referencing `f633046`) |
| `5ed6dbd` | CI updates — became the closure reference in `v0.7c_freeze.md` after `921acb1` |
| `921acb1` | Documentation: Figshare DOI; updated closure reference in `v0.7c_freeze.md` to `5ed6dbd` |
| `3a3f78a` | HEAD of `refs/heads/v0.7c` |
| `d1bb23a` | Merge → `main`, tagged `v0.7c` |

**Note:** The scientific verification is at `f633046`.
The reference `5ed6dbd` in the published `v0.7c_freeze.md` reflects a
later documentation update; it is not the scientific verification commit.

**P1 full run:** DEFERRED — NOT STARTED. Publication does not imply
P1 completion.

See `records/v0.7c_publication.md` for the full record.

---

## [v0.7c] — 2026-12-26 — Verification closed

**Figshare DOI:** [10.6084/m9.figshare.35497960](https://doi.org/10.6084/m9.figshare.35497960)

**AsPredicted #334,262 (P1 full run):** [https://aspredicted.org/en49fc.pdf](https://aspredicted.org/en49fc.pdf)

**Status:** Verification branch CLOSED. P1 full run DEFERRED.

### Added

- `tests/oracle_n16.py` — independent memory-bounded oracle (chunk=2, mass explicit, no imports from v0.7b).
- `tests/test_oracle_n16.py` — 32/32 Gate 0-5 tests at N=4,6 vs original_impl.
- `tests/test_oracle_n16_gate67.py` — Gate 6-7 at N=16 (oracle chunk=2 vs v0.7b chunk=1).
- `records/n16_equivalence_gate.md` — detailed Gate 0-7 record.
- `records/v0.7c_freeze.md` — official closure record.

### Gate results

| Gate | Test | N | Result |
|---|---|---|---|
| 0 | constants match | — | PASS |
| 1 | initial_state | 4, 6 | PASS |
| 2 | V_ee, potentials | 4, 6 | PASS |
| 3 | X, Y, Z, T | 4, 6 | PASS |
| 4 | 6 orderings | 4, 6 | PASS |
| 5 | Strang P1, N3 | 4, 6 | PASS |
| 6 | oracle vs v0.7b — 7 ops | 16 | PASS (max_abs=0.0, rel_l2=0.0) |
| 7 | oracle vs v0.7b — Strang P1 | 16 | PASS (max_abs=0.0, rel_l2=0.0) |

**Gate 0-5:** 32/32 tests passed.

**Gate 6-7:** N=16 comparisons completed. Seeds 600 and 700.
Oracle chunk=2, v0.7b chunk=1. `max_abs=0.0`, `rel_l2=0.0`.

### Scope of the result

Numerical agreement for the explicitly tested operations and the tested N=16 P1 Strang step. Does NOT establish:
- Completion or correctness of a 2000-step P1 run.
- Numerical equivalence of all six orderings at N=16.
- Long-run stability or convergence.
- Any physical or scientific conclusion from a full production run.

### Closure decision

- `v0.7c` scientific verification closed at commit `f633046`
  (Gate 6–7 PASS recorded).

  The closure record was created at `8d232b5`.
  The published `records/v0.7c_freeze.md` subsequently references
  `5ed6dbd`, following the documentation update in `921acb1`.
  That later reference is a repository/CI commit, not the
  scientific verification commit.

  See `records/v0.7c_publication.md` for the provenance.
- No further changes authorized on `v0.7c`.
- `v0.7` and `v0.7b` remain unchanged.

### Deferred work

**P1 full run: DEFERRED — NOT STARTED.** Requires a separate execution plan:
- Checkpoint and restart integrity.
- Runtime and memory feasibility.
- Recovery after interrupted sessions.
- Verification of uninterrupted vs resumed execution.
- Explicit authorization before production execution.

Any checkpoint implementation or full-run infrastructure must be developed on a new branch, not retrofitted into v0.7c.

### Final status

- `v0.7`: CLOSED
- `v0.7b`: CLOSED
- `v0.7c`: CLOSED
- `P1 full run`: DEFERRED

**Verification closure is not production-run completion.**

---

## [v0.7b] — 2026-12-26 — Chunked ops + N=16 execution gate

**Status:** Implementation branch CLOSED.

### Added

- `_apply_vee_chunked(psi, dt, chunk=1)` — chunked V_ee (broadcast fixed).
- `_apply_potentials_chunked(psi, dt, chunk=1)` — in-place V_nuc + chunked V_ee.
- `_kinetic_block_chunked(psi, dt, ordering, chunk=1)` — per-op chunk axis, no halo.
- `_itp_step_strang_chunked(psi, dt, ordering, chunk=1)` — Strang step with chunked ops.
- `tests/original_impl.py` — frozen v0.7 snapshot for equivalence testing.
- `tests/test_chunked_equivalence.py` — 80/80 equivalence tests at N=4,6.
- `records/v0.7b_execution_gate.md` — N=16 execution gate + chunk=2 comparison.

### Results

- 80/80 equivalence tests (N=4,6) — max_abs < 1e-12, rel_l2 < 1e-12.
- N=16 execution gate:
  - chunk=1: PASS, step_time=177.93s, peak RSS=8.701 GB.
  - chunk=2: PASS, step_time=177.13s, peak RSS=8.699 GB.
  - dtype=complex128, norm=0.9999999999995662, all finite.
- Decision: chunk=1 retained as default. No material advantage for chunk=2.

### Scope

Execution feasibility for ONE step at N=16. No claim of:
- Full P1 feasibility (2000 steps ~ 4+ days at chunk=1).
- N=16 numerical equivalence vs v0.7 (addressed separately in v0.7c).
- Absolute peak RSS.

---

## [v0.7] — 2026-12-26 — Energy, analysis, unitary step

**Status:** Frozen reference (main branch). v0.7 closed.

### Added

- `src/pwd_walks/energy.py` — `energy_total`, `energy_comparison`, `s2_below_threshold`.
- `HeliumWalk.energy_total()` — method delegation to energy.py.
- `src/pwd_walks/analysis.py` — S1 scaling, S2 energy+decay, box 1e-6, restart, Table 4/5.
- `src/pwd_walks/unitary_step.py` — U(Π) for S1, `gap_at_zero`.
- `scripts/run_n16.py` — workstation-only N=16 runner.
- `tests/test_energy_analytic.py` — delta-state test, -10.0 verified.
- `tests/test_analysis_smoke.py` — analysis end-to-end smoke.

### Changes

- **Amendment A2 revoked.** Box-confinement threshold stays at frozen 1e-6 (s5:38, Table 2). Post-hoc threshold relaxation prohibited.
- `protocol.py` threshold corrected 1e-3 → 1e-6.
- `run_itp` accepts `method=` (device copy is reference; sync note recorded).

### Audit records (v0.6)

- `records/v0.6_audit.md` — A6 (single tree, energy_total missing), A7 (S1/S2), A2 (ref values), A3 (unitary_step, S1 non-discriminating), Correction to A1.
- A3 derived consequence: S1 cannot discriminate orderings; only S2 can.
- Correction: v0.6_freeze.md v0.4 claim was aspirational (energy_total not implemented).

### Not claimed

- No Section 6 results.
- No H₁ verdict.
- No N=16 results (addressed in v0.7b, v0.7c).

---
