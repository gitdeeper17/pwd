# v0.7c — N=16 Equivalence Gate

**Date:** 2026-12-26
**Status:** Gate 0-7 PASS.

---

## Branches

- `main`: `2f021ea` — v0.7 frozen, untouched.
- `v0.7b`: `7b88d79` — chunked ops, execution gate, chunk=2 comparison, untouched.
- `v0.7c`: `5161798` (Gate 0-5) + this update (Gate 6-7) — independent oracle + equivalence.

---

## Gate results

| Gate | Test | N | Result |
|---|---|---|---|
| 0 | constants match | — | PASS |
| 1 | initial_state (documented formula) | 4, 6 | PASS |
| 2 | V_ee, potentials | 4, 6 | PASS |
| 3 | X, Y, Z, T single-op | 4, 6 | PASS |
| 4 | six orderings | 4, 6 | PASS |
| 5 | Strang P1, N3 | 4, 6 | PASS |
| 6 | oracle vs v0.7b — initial_state, vee, potentials, X, Y, Z, T | 16 | PASS |
| 7 | oracle vs v0.7b — Strang P1 | 16 | PASS |

**Gate 6 results (N=16, seed=600):**
- initial_state: max_abs=0.0, rel_l2=0.0
- vee: max_abs=0.0, rel_l2=0.0
- potentials: max_abs=0.0, rel_l2=0.0
- X: max_abs=0.0, rel_l2=0.0
- Y: max_abs=0.0, rel_l2=0.0
- Z: max_abs=0.0, rel_l2=0.0
- T: max_abs=0.0, rel_l2=0.0

**Gate 7 results (N=16, seed=700):**
- Strang P1: max_abs=0.0, rel_l2=0.0

---

## What this means

N=16 numerical equivalence is demonstrated between the
independent memory-bounded oracle (oracle_n16.py, chunk=2)
and v0.7b (chunk=1) for the tested operations and P1 Strang
step, on the specific seeds tested (600 for Gate 6, 700 for Gate 7).

**This does NOT claim:**
- Equivalence for all possible states/seeds.
- Equivalence of all v0.7 behavior at all sizes.
- That v0.7b is a scientific revision of v0.7.

---

## Gate 0 limitation (recorded)

The `initial_state` comparison verifies agreement with the documented
v0.7 formula, not with a historical snapshot of HeliumWalk.

---

## P1 full run

**Locked.** Not authorized until an explicit decision.
v0.7b remains the execution branch. v0.7c is verification only.

---

## Scope

- No new scientific version. v0.7c is an engineering verification branch.
- No retrospective change to v0.7 or v0.7b results.
