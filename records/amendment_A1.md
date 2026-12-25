# Amendment A1 — Protocol Section 5 (before any N=16 run)

**Date:** 2026-12-25
**Status:** RECORDED — before any N=16 execution.
**Trigger:** v0.6 RK2 diagnostic on N=4, a=0.5, dt-scaling ratio 1.34
(not 4). Spatial floor (a=0.5, ε=0.25) dominates dt-error on Termux.

---

## What changes

### Method

`method="strang"` (v0.5: exp(-dt·V) potentials + Euler kinetic).
RK2 (`v0.6`, `_kinetic_block_rk2`) is **tested and archived**, but
**not used** in N=16. Cost ×2 with no gain at the floor (ratio 1.34).

### dt (primary)

`dt = 0.05` (frozen as before).

### dt (fallback, pre-recorded)

If the dt convergence check at N=16 **fails** (`rel > 0.5%`), re-run
with `dt = 0.025` and report both values together.
No `dt < 0.025` without a new amendment.

---

## Justification

At N=4, a=0.5, the spatial floor dominates:
- v0.5 (Euler kinetic): dt-ratio 1.74
- v0.6 (RK2 kinetic): dt-ratio 1.34 (approaches 1, not 4 → floor)

At N=16, a=0.25: the floor is expected to drop ~×4, restoring meaning
to the dt check. If not, the result is inconclusive — the threshold is
not relaxed.

This amendment is made **before** any N=16 results. Any later
amendment would be p-hacking.

---

## What stays frozen (unchanged)

- N = 16, a = 0.25 (Section 5.2)
- ε = 0.03 (Section 5.4)
- E_ref = -2.9037 (Section 5.4)
- T = 2000 (Section 5.5)
- Singlet projection (Section 5.5)
- Four convergence checks + thresholds (Section 5.6)
- Structural signature S1 ∧ S2 (Section 4.4)
- Falsification criteria F-nec, F-suf, F-none (Section 3.3)

---

## What is archived (not used in N=16)

- `_kinetic_block_rk2` and `_itp_step_strang_rk2` (v0.6) — kept for
  comparison, not used.
- `test_rk2_reduces_dt_error` (T20) — kept as mechanism test.

---

## What NOT to do on Workstation

- Do NOT run RK2 first — start with `method="strang"` as specified.
- Do NOT relax the 0.5% threshold because "N=16 is harder".
- Do NOT interpret any difference between P and N before the three
  convergence checks pass — pre-convergence differences are floor,
  not physics.

---

## Termux is done

Termux revealed three bugs and proved dt is no longer the problem:
- v0.2: Euler potentials → dt error 8.9%
- v0.3: Strang + Euler → 4.6% (symmetric structure, first-order factors)
- v0.4: total energy → exposed the potential-only metric as misleading
- v0.5: exp(-dt·V) potentials → 0.66% (removed the O(dt) potential error)
- v0.6: RK2 kinetic → ratio 1.34 (spatial floor — stop)

What remains cannot be resolved on the phone. It is resolved by a
finer grid (a=0.25 at N=16) on a workstation.
