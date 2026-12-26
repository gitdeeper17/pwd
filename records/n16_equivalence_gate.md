# v0.7c — N=16 Equivalence Gate

**Date:** 2026-12-26
**Status:** Gate 0-5 PASS (N=4, N=6). Gate 6-7 pending (N=16).

---

## Branch

- `main`: `2f021ea` — v0.7 frozen, untouched.
- `v0.7b`: `7b88d79` — chunked ops, execution gate, chunk=2 comparison, untouched.
- `v0.7c`: `72d5897` — independent oracle + equivalence tests.

---

## What v0.7c is

- Independent memory-bounded oracle: `tests/oracle_n16.py`.
- Does NOT import from `palindromic_helium`. No calls to `_chunked`,
  `_coin_axis`, `_apply_vee`, `_apply_potentials`, `_kinetic_block`,
  `_itp_step_strang`.
- Constants re-derived from v0.7 specification.
- `initial_state` literal transcription of v0.7 formula.
- Update order preserved exactly (g1 -> update -> g2 -> update).
- Chunking is memory-only (chunk=2, different from v0.7b's chunk=1).
- `mass` is an explicit parameter (default 1.0).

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
| — | coin_axis axis_idx=1 explicit | — | PASS |

**Total: 32/32 PASS in 19.47s.**

---

## Gate 0 limitation (recorded)

The `initial_state` comparison verifies agreement with the documented
v0.7 formula, not with a historical snapshot of HeliumWalk.

---

## Pending gates

| Gate | Test | N |
|---|---|---|
| 6 | oracle vs v0.7b (single ops, chunk=2 vs chunk=1) | 16 |
| 7 | oracle vs v0.7b (Strang P1) | 16 |

**P1 full run: locked. Not authorized until Gate 7 PASS.**

---

## Scope

- No new scientific version. v0.7c is an engineering verification branch.
- No retrospective change to v0.7 or v0.7b results.
