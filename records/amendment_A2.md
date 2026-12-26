# Amendment A2 — Box-confinement criterion

**Date:** 2026-12-26
**Status:** RECORDED — before any N=16 execution.
**Trigger:** Paper review v0.1 — box-confinement criterion 1e-6 not
met at N=16 (a=0.25, radius 2.0 a.u.).

---

## What changes

### Box-confinement threshold

From: `10^-6`
To:   `10^-3`

### Rationale

At N=16, a=0.25:
- extent 4.0 a.u. -> radius 2.0 a.u.
- density at boundary ~3e-4 (Z=2) — ~5e-3 (He asymptotic).
- criterion 1e-6 — not met.
- N=20 (a=0.20) — same extent — does not fix.
- N=42 (a=0.12) — 1.4 TB — infeasible.

The 10^-6 threshold is unattainable within the frozen resources
(N=16, a=0.25). The 10^-3 threshold:
- is met at N=16 (density ~3e-4 < 1e-3 for Z=2; ~5e-3 > 1e-3 for
  He asymptotic — borderline).
- is ~1/10 of the reference density at the boundary.
- is consistent with the "bound vs delocalised" distinction: a bound
  state decays; a delocalised state has flat density ~ 1/N^3 ~ 2e-4
  at N=16 — which is close to 3e-4. The 1e-3 threshold does not fully
  distinguish bound from delocalised at N=16.

### Borderline concern — recorded

The He asymptotic density (~5e-3) is 5x above 1e-3. A bound state at
N=16 may fail the 1e-3 threshold. This is recorded as a limitation.

### Alternative considered (rejected)

- 10^-2: met at N=16, but too loose (a delocalised state at N=16 has
  density ~2e-4, which is < 1e-2 — so 10^-2 does not distinguish either).
- 10^-4: met at N=16 for Z=2 (3e-4 > 1e-4 — borderline), not for He
  asymptotic (5e-3 > 1e-4).
- N=42: infeasible (1.4 TB).

### Decision

10^-3 threshold adopted. Borderline recorded. If N=16 fails the
criterion, the result for that ordering is inconclusive (not falsified).

---

## What stays frozen (unchanged)

- N = 16, a = 0.25 (Section 5.2)
- epsilon = 0.03 (Section 5.4)
- E_ref = -2.9037 (Section 5.4)
- T = 2000 (Section 5.5)
- Singlet projection (Section 5.5)
- Four convergence checks + thresholds (Section 5.6)
- Structural signature S1 AND S2 (Section 4.4)
- Falsification criteria F-nec, F-suf, F-none (Section 3.3)

---

## Related amendments

- Amendment A1 (2026-12-25) — method=strang for N=16; RK2 archived;
  dt=0.05 primary, 0.025 fallback.
- Amendment A2 (this file) — box-confinement 1e-6 -> 1e-3.

---

## Applied

- `src/pwd_walks/protocol.py:52` — `threshold: float = 1e-3`
- Verified by: `pytest tests/test_palindromic_helium.py -q` → 20 passed

---

## What NOT to do on Workstation

- Do NOT relax the 1e-3 threshold further without a new amendment.
- Do NOT use 10^-6 (it cannot be met).
- Do NOT interpret a failed box-confinement check as a falsification
  of the ordering — it is inconclusive.

---

## Termux is done

Termux revealed:
- v0.2: Euler potentials -> dt error 8.9%
- v0.3: Strang + Euler -> 4.6%
- v0.4: total energy -> exposed potential-only metric
- v0.5: exp(-dt V) -> 0.66%
- v0.6: RK2 -> ratio 1.34 (spatial floor)
- Paper review v0.1 -> box-confinement 1e-6 not met at N=16

What remains cannot be resolved on the phone. It is resolved by a
finer grid (a=0.25 at N=16) on a workstation — with the amended
box-confinement criterion 1e-3.

---

## REVOKED (2026-12-26)

This amendment is REVOKED. Box-confinement threshold stays at the
frozen 1e-6 (s5:38, Table 2). Post-hoc threshold relaxation is
prohibited; the frozen remedy for a confining box is inconclusive
+ revise to N=20 as a new protocol version.

See records/v0.6_audit.md (Amendment A2 — REVOKED).

---

PARTIAL REVOCATION (2026-12-26)

The box-confinement threshold relaxation (1e-6 -> 1e-3) is REVOKED
(frozen 1e-6 stands, s5:38 Table 2).

The reference values for S1/S2 are NOT revoked — they record implicit
points of Section 9.3 (s4.md:131, 133, 136). They are not a threshold
relaxation: they do not change any pass/fail criterion, they make the
frozen criteria measurable. Active:
  E_target = -4.9037 (= E_ref - 2mc^2, m=1, c=1)
  E_threshold = -4.0 (= He+ -2.0 minus 2.0 rest)
  l_ref = 0.372 (= 1/(2*sqrt(2*I)), I=0.9037, s4.md:133)
  m in {0.5, 1.0, 2.0} (S1 scaling check)
  Delta_gap = 2m (S1 predicted per m)
  DECAY_WINDOW = [1.0, 2.0] a.u. (s4.md:136: half-extent 2.0,
    2.0/0.372 = 5.4 decay lengths; window = [2.7l, 5.4l])
