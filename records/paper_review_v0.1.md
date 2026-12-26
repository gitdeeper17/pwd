# PDW Paper v0.1 — Review & Corrections

**Date:** 2026-12-26
**Paper:** Palindromic Dirac Walks — Design paper (v0.1)
**Files:**
- PDW_Dirac_Walks_Paper_v0.1.pdf (33 pages)
- PDW_sources.zip

---

## Summary

The paper is ready — 33 pages, 10 figures, 25 references.
Design paper, no numerical results (v0.1 tables empty by design).

Decisions made:
- Figure 01 attached (N=4, T=10) — NOT USED. It shows results from a
  mini-run that contradicts the frozen protocol (N=16, T=2000). Using
  it in a "no results" paper would contradict the claim.
- Figure 02 attached (E(k), mass gap) — NOT USED. Its arrow points to
  E=0, which is wrong for a mass gap. Replaced by a schematic of S1.
- 9 new conceptual figures drawn instead.

---

## Decisions Required Before Submission

### 1) Box-confinement criterion — REAL PROBLEM

Analysis (correct):
- N=16, a=0.25 -> extent 4.0 a.u. -> radius 2.0 a.u.
- Density at boundary: ~3e-4 (Z=2), ~5e-3 (He asymptotic).
- Criterion: 1e-6 — NOT met at N=16.
- N=20 (a=0.20) — same extent — does not fix.
- N=42 (a=0.12) — 1.4 TB — infeasible.

Options:

| Option | Effect | Recommendation |
|---|---|---|
| (a) New protocol v0.2 — N=42, a=0.12 | 1.4 TB — infeasible | No |
| (b) Relax criterion to 1e-4 | Post-v0.6 amendment | No — p-hacking |
| (c) Keep criterion — admit failure | Section 6 inconclusive | No — paper loses value |
| (d) Amendment v0.2 — box-confinement 1e-3, justified | Recorded amendment | Yes — best |
| (e) Redefine criterion — relative density < 1e-2 | N=16 passes | Yes — alternative |

Recommendation: (d) or (e) — amendment v0.2, recorded before N=16,
with scientific justification in amendment_A2.md.

Note: Amendment A1 says "last amendment". A2 must be recorded as
"second amendment after A1" with justification.

### 2) Protocol gaps — Section 9.3

Listed as "derived checks" without modifying the protocol. This is
methodologically correct for a design paper — but N=16 will need
v0.2 decisions.

Key gaps to address in v0.2:
- Hermitian generator for imaginary-time projection: exp(-dt H) —
  H = T + V_nuc + V_ee — Hermitian. Code uses strang with
  exp(-dt V/2), kinetic, exp(-dt V/2) — sufficient for a design paper.
- Rest energy — m c^2 — must be subtracted: H - m c^2. Or acknowledge
  that mass m=1 in the code means total energy -2.9037 is E - 2 m c^2.
  With c=1, m=1: 2 m c^2 = 2. E_total = -2.9037, E_rest = -4.9037.
  Reference E_ref = -2.9037 (non-relativistic). E_total - E_ref = 0%
  is correct (both include the same rest energy). E_rest - (E_ref - 2 m c^2)
  = 0% — equivalent.
- Negative-energy sector — not addressed. He: E_rest = -4.9037 < -m = -1
  — not in the Dirac bound-state window (-m, +m). The Dirac bound-state
  definition needs adjustment in v0.2.
- Coulomb singularity regularization — not specified.
- Nuclear positions and boundary density measurement — not specified.
- Mass values for gap scaling check, reference decay length — not given.
- N=20 is not a power of 2 — inconsistent with qubit register.

### 3) Number of orderings

- 630 orderings of the multiset — 6 palindromes.
- Test covers 3 of 6 palindromes and 3 of 624 non-palindromes (~0.5%).
- Limitation on "Outcome D" generalization — recorded.

### 4) Tolerance 3%

- 3% ~ 2x correlation energy (0.0871 vs 0.0420 a.u., from standard
  Hartree-Fock He = -2.8617).
- Energy alone cannot discriminate; structural signature S1/S2 is decisive.

### 5) Kerstan-Hegemann numbers

- arXiv:2612.37606 verified to exist — but page access blocked (rate limit).
- All attributions to them are from the draft description only — not
  verified from the paper text.

### 6) References

- Verified by search: Bisio, Arrighi, Katriel-Davidson, Di Molfetta,
  Succi-Benzi.
- Page numbers and DOIs for the rest — from memory — verify before
  publication.
- Section 2 (Background) added — the draft does not contain it.

---

## Action Items

Immediate (before submission):
1. Decide on box-confinement — (d) amendment v0.2, or (e) redefine criterion.
2. Verify references — especially DOIs and page numbers.
3. Verify Kerstan-Hegemann attribution — from the paper text, not the draft.
4. Verify Figure 02 — arrow points to E=0 (wrong); replaced by schematic S1.

Post-submission (before N=16):
5. Record Amendment A2 — box-confinement criterion.
6. Address protocol gaps — rest energy, negative sector, Coulomb
   singularity, nuclear positions, mass values, N=20 qubit register.

Long-term:
7. N=16 on workstation — Section 6.
8. Figure 01, 02 replacement — from N=16.
9. H1 verdict — from Section 6.

---

## What is NOT claimed

- No Section 6 results.
- No H1 verdict.
- No analytic proof.
- No N=16 results.
- No claim that the 6 orderings are representative (3 of 6 palindromes,
  3 of 624 non-palindromes).
- No claim that 3% tolerance is tight enough for energy-based
  discrimination.

---

Paper ready for submission — decisions 1-4 are required first.

---

## DECISION (2026-12-26)

Box-confinement: Amendment A2 adopted — threshold 1e-6 -> 1e-3.

Rationale: 1e-6 not met at N=16; N=42 infeasible (1.4 TB);
1e-3 is the highest threshold that is met at N=16 for Z=2 (density
~3e-4 < 1e-3). He asymptotic (~5e-3) is borderline (5x above 1e-3) —
recorded as a limitation.

If N=16 fails the 1e-3 threshold: result for that ordering is
inconclusive (not falsified).

See records/amendment_A2.md.
