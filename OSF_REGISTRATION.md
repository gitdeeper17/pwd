# OSF Pre-Registration — pwd

**Title:** Palindromic Dirac Walks (pwd) — v0.7c: numerical verification of the palindromic ordering condition for Dirac structure and bound states in helium with electron–electron interaction

**Author:** Samir Baladi
**Email:** riteofrenaissance@proton.me
**ORCID:** 0009-0003-8903-0029

**Date registered:** 2026-12-28
**Registration type:** OSF Preregistration
**Registry:** OSF Registries
**DOI:** 10.17605/OSF.IO/TRUWS
**OSF ID:** osf.io/truws
**License:** CC-By Attribution 4.0 International

**Public archives:**
- Zenodo (latest archived release, v0.6): 10.5281/zenodo.25630199
- Figshare (v0.7c): 10.6084/m9.figshare.35497960
- AsPredicted (pwd — P1 full run): https://aspredicted.org/en49fc.pdf (ID: 334262)
- GitHub: https://github.com/gitdeeper17/pwd
- OSF registration: https://doi.org/10.17605/OSF.IO/TRUWS
- Design paper: paper/v0.1/PDW_Dirac_Walks_Paper_v0.1.pdf

---

## Overview

### Research questions or hypotheses

**Q1 (necessity).** Does every ordering that exhibits Dirac structure and bound states at N=16 (S1 ∧ S2 pass) have a palindromic step?

**Q2 (sufficiency).** Does every palindromic ordering at N=16 exhibit Dirac structure and bound states (S1 ∧ S2 pass)?

**H1.** Palindromic ordering is necessary and sufficient for Dirac structure and bound states in helium when electron–electron interaction is present.

**H0.** At least one direction fails (F-nec, F-suf, or both).

**Operationalization.** Six deterministic orderings of one imaginary-time step (three palindromic: P1, P2, P3; three non-palindromic: N1, N2, N3). For each ordering:
- S1 = mass gap at k=0 from U(Π) at V=0, scaling with m ∈ {0.5, 1.0, 2.0} as 2m within 3%.
- S2 = energy_total < −4.0 a.u. (walk scale, He⁺ threshold minus 2mc²) AND decay length ℓ matched to l_ref = 0.372 a.u. within 3% on r ∈ [1.0, 2.0] a.u.
- ordering_pass = S1 ∧ S2.

**Falsification criteria (Section 3.3):**
- F-nec: a non-palindromic ordering passes ordering_pass.
- F-suf: a palindromic ordering fails ordering_pass.
- F-none: neither F-nec nor F-suf triggered → H1 survives (scoped to helium).

**Not claimed:** full 2000-step P1 run; equivalence of all six orderings at N=16; long-run stability; any physical or scientific conclusion from a full production run.

### Foreknowledge of data or evidence

**Data does not yet exist.** No part of the data that will be used for this analysis plan exists, and no part will be generated until after this plan is registered.

### Explanation of foreknowledge and managing unintended influences

No P1 data exists yet. The prior verification (v0.7c, Gate 0–7) at N=16 used a single step (177.93 s, chunk=1) and is a separate gate, not part of the P1 hypothesis test. The v0.7c results are recorded in records/v0.7c_freeze.md and are not used to inform the P1 analysis plan. The P1 protocol (N=16, 2000 steps, dt=0.05, T=2000, 6 orderings, singlet projection) is frozen in records/preregistration.md and configs/v0.1.yaml before any P1 data generation.

---

## Research Design

### Study type

**Simulation study:** Using existing or synthetic data to assess performance of a model, mimic operation of an existing or proposed system, or predict possible outcomes in a controlled context.

### Intention for causal interpretation

**No causal relationship inferred:** This study is not intended to inform a causal relationship.

### Blinding of experimental treatments

**No blinding is involved.**

### Additional blinding during research or analysis

Not applicable. Simulation study — deterministic numerical experiment, no human participants, no treatment assignment, no blinding procedures.

### Study design

Simulation study — deterministic numerical experiment.

Protocol (frozen, Section 5):
- Lattice: 3D cubic, N=16 per dimension per electron, a = 0.25 a.u., open boundary.
- Qubits: 28 (24 position + 4 spinor).
- Time step: Δt = 0.05 a.u.
- Projection: T = 2000 imaginary-time steps.
- Singlet projection: mandatory.
- Method: "strang" (A1 amendment), complex128, chunk=1 (v0.7b default).
- Seeds: deterministic (no stochastic sampling).

Six orderings of one imaginary-time step (same multiset {X, Y, Z, Z, Y, X, Θ}):
- Three palindromic: P1 = XYZΘZYX, P2 = ZYXΘXYZ, P3 = XZYΘYZX.
- Three non-palindromic: N1 = YZXΘXYZ, N2 = ZYXΘZYX, N3 = ΘXYZZYX.

For each ordering, one P1 full run (2000 steps). No repetition, no randomization, no counterbalancing.

Per-ordering measurements:
- S1: mass gap at k=0 from U(Π) at V=0, scaling with m ∈ {0.5, 1.0, 2.0} as 2m within 3%.
- S2: energy_total < −4.0 a.u. (walk scale) AND decay length ℓ matched to l_ref = 0.372 a.u. within 3% on r ∈ [1.0, 2.0] a.u.
- Convergence gates (Section 5.6): dt (0.05 vs 0.025), projection (|E(T) − E(T−200)| < 1e−5), initial_state (Zeff ∈ {2.0, 1.6875}), box_confinement (ratio < 1e−6).

Falsification criteria (Section 3.3):
- F-nec: a non-palindromic ordering passes S1 ∧ S2.
- F-suf: a palindromic ordering fails S1 ∧ S2.
- F-none: neither F-nec nor F-suf triggered → H1 survives (scoped to helium).

Frozen protocol hash: records/preregistration.md + configs/v0.1.yaml. No post-hoc threshold changes. No retries, no resumes.

Not claimed: full 2000-step P1 run; equivalence of all six orderings at N=16; long-run stability; any physical or scientific conclusion from a full production run.

### Randomization

Not applicable. Deterministic numerical experiment — no randomization, no random seeds, no stochastic sampling. Each of the six orderings is run once from a deterministic initial state (HeliumWalk.initial_state with Zeff=2.0).

---

## Sampling

### Data collection procedures

Simulation study — deterministic numerical experiment. No human participants, no sampling frame, no recruiting.

Data generation procedure:
- One deterministic initial state per ordering: HeliumWalk.initial_state(Zeff=2.0), a hydrogenic 1s product projected onto spin-singlet.
- Six deterministic orderings of one imaginary-time step (same multiset {X, Y, Z, Z, Y, X, Θ}):
  - Palindromic: P1 = XYZΘZYX, P2 = ZYXΘXYZ, P3 = XZYΘYZX.
  - Non-palindromic: N1 = YZXΘXYZ, N2 = ZYXΘZYX, N3 = ΘXYZZYX.
- For each ordering: one P1 full run of T = 2000 imaginary-time steps at N = 16, a = 0.25 a.u., dt = 0.05, method = "strang", complex128, chunk = 1, singlet projection mandatory.
- Sources: Python 3.10+, NumPy (no external dataset, no human subjects, no third-party data).
- Platform: workstation or Colab Pro (N=16 requires ~30 GB RAM for complex128; Colab Free is insufficient).

Inclusion criteria: all six orderings (P1–P3, N1–N3) are included by design; no ordering is excluded a priori.

Exclusion criteria: none. An ordering is declared inconclusive only if a convergence gate fails (see Analysis Plan).

Expected duration of data collection: one P1 full run per ordering; runtime is hardware-dependent (v0.7c one-step N=16 measurement: 177.93 s at chunk=1, ~3 minutes; 2000 steps extrapolate to ~4+ days on Colab Free, but P1 is not run on Colab Free).

Data will not exist until after this registration is published. The frozen protocol is in records/preregistration.md and configs/v0.1.yaml.

### Sample size

Unit of analysis: one ordering at a time.

Sample size: 6 orderings, each run once (deterministic, no repetition).

- Three palindromic orderings: P1, P2, P3.
- Three non-palindromic orderings: N1, N2, N3.

Planned sample size per ordering: one P1 full run (2000 imaginary-time steps at N=16).

No sampling; the six orderings are the complete set of tested orderings within the frozen protocol (Section 4.3). No multi-level or mixed design.

### Sample size rationale

Deterministic numerical experiment — no power analysis is applicable.

Rationale: six orderings constitute the complete set of tested orderings within the frozen protocol (Section 4.3). The protocol is not a sampling study; it is a falsification test of H1 (palindromic ordering is necessary and sufficient) against a fixed finite set of six orderings.

The choice of six orderings (three palindromic, three non-palindromic) is a design parameter of the frozen protocol, not a sample size determined by power analysis. No sample size can be adjusted after P1 begins.

Reference: Section 5 (frozen protocol), Section 4.3 (six orderings), Section 3.3 (falsification criteria).

### Starting and stopping rules

No pilot testing phase. The protocol is frozen; no preliminary data will be generated before P1 begins.

Starting rule: P1 begins only after:
1. v0.7c verification is closed (already closed at commit 921acb1).
2. Workstation or Colab Pro with sufficient memory (~30 GB RAM for complex128) is available.
3. Explicit authorization for the P1 full run is given.

Stopping rule: P1 stops when:
1. All six orderings (P1, P2, P3, N1, N2, N3) have completed one P1 full run each (2000 steps), OR
2. A convergence gate fails for a given ordering (the ordering is then declared inconclusive), OR
3. An unrecoverable error (out of memory, hardware failure) terminates a run (no retry, no resume).

No early stopping for efficacy or futility. No adaptive sampling. No data-driven termination.

---

## Variables

### Manipulated variables

Manipulated variable: the ordering of one imaginary-time step.

Levels (six orderings, deterministic, no randomization):
- Palindromic: P1 = XYZΘZYX, P2 = ZYXΘXYZ, P3 = XZYΘYZX.
- Non-palindromic: N1 = YZXΘXYZ, N2 = ZYXΘZYX, N3 = ΘXYZZYX.

Θ = mass (T) factor. Same multiset {X, Y, Z, Z, Y, X, Θ} across all six.

The ordering is the only manipulated variable. All other protocol parameters are frozen:
- N = 16, a = 0.25 a.u., open boundary.
- 28 qubits (24 position + 4 spinor).
- dt = 0.05 a.u., T = 2000 imaginary-time steps.
- Singlet projection: mandatory.
- method = "strang", complex128, chunk = 1.
- Initial state: HeliumWalk.initial_state(Zeff=2.0) — deterministic, no random seed.

No randomization. No treatment arm assignment. No counterbalancing.

### Measured variables

Measured variables per ordering (one P1 full run per ordering):

1. **S1 — mass gap at k=0.**
   Source: unitary_step U(Π) at V=0 (potentials off).
   Computed from eigenphases of U(Π) at k=0: E = φ/dt.
   Compared to 2m for m ∈ {0.5, 1.0, 2.0} within 3%.
   Binary: S1_pass = (gap > 0) AND (|gap − 2m|/(2m) ≤ 0.03) for all three m.

2. **S2 — bound-state support.**
   2a. Energy: energy_total < −4.0 a.u. (walk scale; He⁺ threshold minus 2mc²).
       E_comparison = E_total + 2mc².
       |E_comparison − (−2.9037)| / 2.9037 ≤ 0.03.
   2b. Decay: fit ρ(r) on r ∈ [1.0, 2.0] a.u. to exp(-r/ℓ); ℓ_fit must match l_ref = 0.372 a.u. within 3%.
   Binary: S2_pass = (energy_total < −4.0) AND (|ℓ_fit − 0.372|/0.372 ≤ 0.03).

3. **Energy_total (walk scale)** — <ψ|H|ψ> with H = Σ(−iα·∇ + βm) + V_nuc + V_ee.
   Source: src/pwd_walks/energy.py.

4. **Energy_comparison** — E_total + 2mc² (Table 4 scale, reference −2.9037).

5. **Convergence gates (Section 5.6):**
   - dt convergence: |E(dt=0.05) − E(dt=0.025)| / |E(dt=0.05)| ≤ 0.005.
   - Projection convergence: |E(T) − E(T−200)| < 1e−5.
   - Initial-state convergence: Zeff ∈ {2.0, 1.6875}; relative change ≤ 0.005.
   - Box-confinement: boundary/peak density ratio < 1e−6 (frozen, A2 revoked).

6. norm, all-finite, dtype (complex128), shape (4,4,16,16,16,16,16,16).

7. Elapsed time, peak sampled RSS.

Derived binary variables:
- ordering_pass = S1_pass ∧ S2_pass.
- energy_ok = |E_comparison − (−2.9037)|/2.9037 ≤ 0.03.
- inconclusive = any convergence gate fails (dt, projection, initial_state, box).

### Indices

Derived variables:

1. **ordering_pass** (per ordering) = S1_pass ∧ S2_pass.
   S1_pass = (gap > 0) AND (|gap − 2m|/(2m) ≤ 0.03) for m ∈ {0.5, 1.0, 2.0}.
   S2_pass = (energy_total < −4.0) AND (|ℓ_fit − 0.372|/0.372 ≤ 0.03).

2. **energy_ok** (per ordering) = |E_comparison − (−2.9037)| / 2.9037 ≤ 0.03.
   E_comparison = E_total + 2mc² (m = 1.0, c = 1.0).

3. **F-nec** = ∃ non-palindromic ordering (N1, N2, N3) with ordering_pass = True AND energy_ok = True.

4. **F-suf** = ∃ palindromic ordering (P1, P2, P3) with ordering_pass = False OR energy_ok = False.

5. **F-none** = (¬F-nec) ∧ (¬F-suf).

6. **Verdict (Section 3.3):**
   - Outcome A: necessity falsified — F-nec = True.
   - Outcome B: sufficiency falsified — F-suf = True.
   - Outcome C: both falsified — F-nec ∧ F-suf.
   - Outcome D: H1 survives (scoped to helium) — F-none.

7. **Inconclusive** = for a given ordering, any convergence gate fails (dt, projection, initial_state, box). An inconclusive ordering is excluded from F-nec/F-suf computation but must be reported.

No composite index is created. All derived variables are binary or categorical.

---

## Analysis Plan

### Statistical models

No statistical model is used. This is a deterministic numerical experiment — no sampling, no random variables, no p-values, no Bayesian inference.

Analysis procedure (deterministic falsification, Section 3.3 + Section 4.4):

For each of the six orderings (P1, P2, P3, N1, N2, N3):

1. **S1 — mass gap at k=0.**
   - Compute U(Π) at k=0, V=0 from unitary_step (src/pwd_walks/unitary_step.py).
   - Eigenphases φ_j of U(Π); E_j = φ_j / dt.
   - Δ_gap = min(E_j > 0) − max(E_j < 0).
   - For m ∈ {0.5, 1.0, 2.0}: check |Δ_gap(m) − 2m| / (2m) ≤ 0.03.
   - S1_pass = (Δ_gap > 0) AND all three m-pass.

2. **S2 — bound-state support.**
   - 2a. Energy: E_total = energy_total(ψ, walk) from src/pwd_walks/energy.py.
         E_comparison = E_total + 2mc².
         Check E_total < −4.0 a.u. (walk scale) AND |E_comparison − (−2.9037)| / 2.9037 ≤ 0.03.
   - 2b. Decay: one-electron marginal density ρ(r); fit exp(−r/ℓ) on r ∈ [1.0, 2.0] a.u.
         Check |ℓ_fit − 0.372| / 0.372 ≤ 0.03.
   - S2_pass = (E_total < −4.0) AND (|ℓ_fit − 0.372|/0.372 ≤ 0.03).

3. **Convergence gates (Section 5.6) — per ordering:**
   - dt: |E(dt=0.05) − E(dt=0.025)| / |E(dt=0.05)| ≤ 0.005.
   - projection: |E(T) − E(T−200)| < 1e−5.
   - initial_state: |E(Zeff=2.0) − E(Zeff=1.6875)| / |E(Zeff=2.0)| ≤ 0.005.
   - box_confinement: boundary/peak density ratio < 1e−6 (frozen; A2 revoked).
   An ordering failing any gate is declared inconclusive.

4. **Falsification criteria (Section 3.3):**
   - F-nec: ∃ non-palindromic ordering (N1, N2, N3) with ordering_pass = True AND energy_ok = True.
   - F-suf: ∃ palindromic ordering (P1, P2, P3) with ordering_pass = False OR energy_ok = False.
   - F-none: (¬F-nec) ∧ (¬F-suf) → H1 survives (scoped to helium).

5. **Verdict (Section 3.3):**
   - Outcome A: necessity falsified (F-nec True, F-suf False).
   - Outcome B: sufficiency falsified (F-nec False, F-suf True).
   - Outcome C: both falsified.
   - Outcome D: H1 survives (F-none).

Controls / checks:
- Positive control: S1 gap at k=0 from unitary_step is checked to be 2m for all orderings and all m ∈ {0.5, 1.0, 2.0} before P1 runs (v0.7c Gate 0–5, 32/32 tests).
- Negative control: not applicable (no treatment, no placebo).
- Manipulation check: not applicable (no human subjects).
- Convergence criteria: dt, projection, initial_state, box_confinement.
- Model assumption tests: not applicable (deterministic).

No subgroup analyses, no interactions, no omnibus tests, no pairwise contrasts.

### Transformations

No transformations are applied. All variables are used in their native units:
- Energy in atomic units (a.u.).
- Length in a.u. (lattice spacing a = 0.25 a.u.; ℓ_fit and l_ref = 0.372 a.u. on r ∈ [1.0, 2.0] a.u.).
- Mass parameter m in {0.5, 1.0, 2.0} (dimensionless in the frozen units).
- Ordering encoded as a categorical label: P1, P2, P3, N1, N2, N3.
- Palindrome flag: boolean (P1–P3 = True, N1–N3 = False).

No centering, no recoding, no log-transformation, no standardization.

### Inference criteria

Inference is deterministic and binary, based on pre-specified thresholds (Section 3.3 + Section 4.4). No p-values, no Bayes factors, no model fit indices, no multiple comparisons correction.

Criteria:
- S1 tolerance: |Δ_gap(m) − 2m| / (2m) ≤ 0.03 for m ∈ {0.5, 1.0, 2.0}.
- S2 energy tolerance: |E_comparison − (−2.9037)| / 2.9037 ≤ 0.03.
- S2 decay tolerance: |ℓ_fit − 0.372| / 0.372 ≤ 0.03.
- S2 energy threshold: E_total < −4.0 a.u. (walk scale).
- S1 gap threshold: Δ_gap > 0.
- Convergence gates: dt ≤ 0.005, projection < 1e−5, initial_state ≤ 0.005, box < 1e−6.

Falsification criteria (pre-specified):
- F-nec: any non-palindromic ordering with ordering_pass = True AND energy_ok = True.
- F-suf: any palindromic ordering with ordering_pass = False OR energy_ok = False.
- F-none: neither F-nec nor F-suf.

Verdict outcomes (Section 3.3): A, B, C, D (no inconclusive verdict at the level of the whole P1; per-ordering inconclusive is possible if a convergence gate fails).

No one-tailed/two-tailed tests. No alpha level. No multiple comparison correction. No post-hoc threshold adjustment.

### Data inclusion and exclusion

All six orderings (P1, P2, P3, N1, N2, N3) are included by design. No ordering is excluded a priori.

Inclusion criteria:
- One complete P1 full run per ordering (2000 imaginary-time steps at N=16, dt=0.05).
- All convergence gates pass (dt, projection, initial_state, box_confinement).

Exclusion criteria:
- An ordering is declared inconclusive (excluded from the F-nec / F-suf computation) if any convergence gate fails:
  - dt convergence fails (>0.005 relative change between dt=0.05 and dt=0.025),
  - projection convergence fails (|E(T) − E(T−200)| ≥ 1e−5),
  - initial-state convergence fails (>0.005 relative change between Zeff=2.0 and Zeff=1.6875),
  - box-confinement fails (boundary/peak density ratio ≥ 1e−6).
- Inconclusive orderings must be reported; they are not falsified and do not enter F-nec / F-suf.

No outlier detection. No data-driven exclusion. No winsorization. No trimming.

If a run terminates due to an unrecoverable error (out of memory, hardware failure), it is not re-run; the affected ordering is declared inconclusive and reported as such.

### Missing data

No missing data. The experiment is deterministic: each of the six orderings is run once, and the output is a single state ψ per ordering after 2000 imaginary-time steps.

If a run fails to complete (out of memory, hardware failure), the affected ordering is declared inconclusive (see Data inclusion and exclusion). No imputation, no deletion, no data augmentation.

### Other planned analysis

Not applicable. No secondary analyses, no exploratory analyses, no subgroup analyses. The falsification test (F-nec, F-suf, F-none) is the only planned analysis.

---

## Other

### Context and additional information

Status at registration:
- v0.7: closed (protocol + frozen reference + analysis). Commit 2f021ea.
- v0.7b: closed (chunked ops, N=16 one-step execution gate). Commit 7b88d79.
- v0.7c: closed (independent oracle, Gate 0–7 verification). Commit 921acb1.
- P1 full run: deferred — not started. No P1 data exists.

Pre-verified gates (v0.7c, separate from P1):
- Gate 0–5: 32/32 tests at N=4, 6 (N=4 and N=6, independent oracle vs original_impl).
- Gate 6–7: N=16, max_abs = 0.0, rel_l2 = 0.0 (seeds 600/700). Independent oracle (chunk=2) vs v0.7b (chunk=1).
These verifications are recorded in records/v0.7c_freeze.md and records/n16_equivalence_gate.md. They are NOT part of the P1 hypothesis test and do not constitute P1 data.

Frozen protocol (Section 5):
- N = 16, a = 0.25 a.u., open boundary.
- 28 qubits (24 position + 4 spinor).
- dt = 0.05 a.u., T = 2000 imaginary-time steps.
- Singlet projection: mandatory.
- method = "strang" (A1 amendment); RK2 (v0.6) archived, not used.
- complex128; chunk = 1 (v0.7b default; chunk=2 evaluated and found to give no material advantage).
- Initial state: HeliumWalk.initial_state(Zeff=2.0), deterministic; no random seeds.

Amendments:
- A1 (2026-12-25): method="strang"; RK2 archived; dt=0.05 primary, dt=0.025 fallback.
- A2 (2026-12-26): REVOKED. Box-confinement threshold stays at frozen 1e−6. Post-hoc threshold relaxation is prohibited. S1/S2 reference values from A2 remain active per s4.md:131–136.

S1 / S2 definitions (Section 4.4):
- S1: mass gap at k=0 from U(Π) at V=0, scaling with m ∈ {0.5, 1.0, 2.0} as 2m within 3%.
- S2: energy_total < −4.0 a.u. (walk scale, He⁺ threshold minus 2mc²) AND decay length ℓ matched to l_ref = 0.372 a.u. within 3% on r ∈ [1.0, 2.0] a.u.

Falsification criteria (Section 3.3):
- F-nec: a non-palindromic ordering passes ordering_pass (S1 ∧ S2).
- F-suf: a palindromic ordering fails ordering_pass or energy_ok.
- F-none: neither F-nec nor F-suf → H1 survives (scoped to helium).

Verdict outcomes (Section 3.3): A (necessity falsified), B (sufficiency falsified), C (both falsified), D (H1 survives).

Repository and DOI:
- GitHub repository: https://github.com/gitdeeper17/pwd
- Branches: main (2f021ea), v0.7b (7b88d79), v0.7c (921acb1).
- Zenodo (latest archived release, v0.6): https://doi.org/10.5281/zenodo.25630199
- Figshare (v0.7c): https://doi.org/10.6084/m9.figshare.35497960
- Website (primary): https://gitdeeper17.github.io/pwd/
- Website (backup): https://pwd-pilot.netlify.app/

Related projects (separate, not part of pwd):
- OGP — Operational Geometry Preservation (Part 1: v1.3-minimal; Part 2: v2.0.0). DOI 10.5281/zenodo.25594479, 10.5281/zenodo.25605167.
- pwd — P1 full run (AsPredicted #334,262). Pre-registration: https://aspredicted.org/en49fc.pdf.

Not claimed:
- Full 2000-step P1 run.
- Equivalence of all six orderings at N=16.
- Long-run stability.
- Any physical or scientific conclusion from a full production run.
- That verification closure (v0.7c) is production-run completion.

Design document: paper/v0.1/PDW_Dirac_Walks_Paper_v0.1.pdf (design paper v0.1, no Section 6 results).

---

## Metadata

**Contributors:** Samir Baladi

**Resource type:** StudyRegistration

**Description:** Palindromic Dirac Walks (pwd) tests whether the palindromic ordering condition — the theorem of Kerstan and Hegemann (2026) for a single mass operator — remains necessary and sufficient for Dirac structure and bound states once electron–electron interaction is present as a genuine two-body term. This is a design paper (v0.1) with a frozen protocol (Section 5) and a closed verification branch (v0.7c). The numerical tables of Section 6 are deliberately empty: a full N=16 P1 run has not been executed. Status at registration: v0.7 closed (2f021ea), v0.7b closed (7b88d79), v0.7c closed (921acb1), P1 full run deferred — not started. Verification results (v0.7c): Gate 0–5 32/32 tests at N=4, 6; Gate 6–7 N=16, max_abs = 0.0, rel_l2 = 0.0 (seeds 600/700). Two structural signatures (Section 4.4): S1 mass gap at k=0 from U(Π) at V=0, scaling with m ∈ {0.5, 1.0, 2.0} as 2m within 3%; S2 energy_total < −4.0 a.u. AND decay length ℓ matched to l_ref = 0.372 a.u. within 3% on r ∈ [1.0, 2.0] a.u. Falsification criteria: F-nec, F-suf, F-none. Six deterministic orderings (three palindromic P1–P3, three non-palindromic N1–N3). Frozen protocol: N=16, a=0.25 a.u., open boundary, 28 qubits, dt=0.05, T=2000, singlet projection, method="strang", complex128, chunk=1. Pre-verified gates (v0.7c) are NOT part of the P1 hypothesis test and are recorded separately. Not claimed: full 2000-step P1 run; equivalence of all six orderings at N=16; long-run stability; any physical or scientific conclusion from a full production run.

**Registration Type:** OSF Preregistration
**Registry:** OSF Registries
**Date Created:** Dec 28, 2026, 1:51 PM
**Date Registered:** Dec 28, 2026, 1:51 PM

**Subjects:** None

**Tags:**
Chunked Computation, Dirac quantum walks, electron-electron interaction, helium, Kerstan-Hegemann, numerical equivalence, Palindromic Dirac Walks, palindromic ordering, Strang Splitting

**Affiliated Institutions:** No affiliated institutions
**Funder Names:** No information
**Language:** No language
**License:** CC-By Attribution 4.0 International

**Registration DOI:** 10.17605/OSF.IO/TRUWS

**APA:** Baladi, S. (2026, December 28). Palindromic Dirac Walks (pwd) — v0.7c: numerical verification of the palindromic ordering condition for Dirac structure and bound states in helium with electron–electron interaction. https://doi.org/10.17605/OSF.IO/TRUWS

**MLA:** Baladi, Samir. "Palindromic Dirac Walks (pwd) — V0.7c: Numerical Verification of the Palindromic Ordering Condition for Dirac Structure and Bound States in Helium with Electron–electron Interaction." OSF, 28 Dec. 2026. Web.

**Chicago:** Baladi, Samir. 2026. "Palindromic Dirac Walks (pwd) — V0.7c: Numerical Verification of the Palindromic Ordering Condition for Dirac Structure and Bound States in Helium with Electron–electron Interaction." OSF. December 28. doi:10.17605/OSF.IO/TRUWS.

---

## Files attached to OSF registration

| File | Size | Purpose |
|---|---|---|
| README.md | ~16.5 KB | Repository root README |
| LICENSE | ~1.2 KB | MIT + CC BY 4.0 |
| PDW_Dirac_Walks_Paper_v0.1.pdf | ~1.7 MB | Design paper v0.1 |
| CHANGELOG.md | ~5.2 KB | Version history |

---

**Center for Open Science**
Terms of Use | Privacy Policy | Status | API | TOP Guidelines
Copyright © 2011-2026

---

## Post-registration note (documentation only)

**Added:** 2026-12-29 — no change to the frozen registration text above.

After this OSF registration was published (2026-12-28), the following
publication metadata updates apply:

- **Zenodo v0.7c publication:** 2026-12-25
  - Version DOI: `10.5281/zenodo.25630199`
  - Concept DOI (all versions): `10.5281/zenodo.25630198`
- **Figshare v0.7c:** `10.6084/m9.figshare.35497960`
- **Scientific verification commit:** `f633046` (Gate 6–7 PASS recorded)
- **Published closure reference:** `5ed6dbd` (in the published `v0.7c_freeze.md`, following documentation update `921acb1`)

The original text of this registration referenced:
- Zenodo latest archived release as v0.6 (now superseded by v0.7c)
- `main (2f021ea)`, `v0.7c (921acb1)` as branch pointers at registration time

These references reflect the state at registration time and are preserved
unchanged. See `records/v0.7c_publication.md` for the full publication record.

**No change** is made to:
- The frozen OSF registration content.
- The DOI `10.17605/OSF.IO/TRUWS`.
- The scientific verification results (Gate 0–7 unchanged).
- P1 deferred status.
