# Palindromic Dirac Walks under Electron–Electron Interaction: Is the Palindrome Still Necessary?

**Draft v0.1 — Sections 1 and 3 only. No numerical results. No claims beyond the stated scope.**

**Author:** Samir Baladi
**Date:** 2026-12-25
**DOI:** [10.5281/zenodo.25630199](https://doi.org/10.5281/zenodo.25630199)

---

## 1. Introduction

Quantum walks provide a discrete-time framework for simulating quantum dynamics with quantum circuits. In a Dirac quantum walk, a spinor evolves on a lattice in discrete steps, each step being a sequence of standard gates. Additional gates introduce nuclear attraction, electron–electron repulsion, a laser field, or a photon. The framework is therefore not an abstract toy model: it is a candidate circuit-level route to atomic and molecular simulation.

A recent result has sharpened this framework considerably. Kerstan and Hegemann showed that Dirac quantum walks can simulate atoms and molecules in three dimensions, including their dynamics and their interaction with classical and quantum light. Their central structural result concerns the ordering of operations inside one time step. In three dimensions, the simplest Dirac walk cannot bind an electron in an atom. The remedy is to write the time step as a palindrome, XYZ Θ ZYX, where the sequence of operations reads the same forwards and backwards. They prove that, in three dimensions, a walk with one mass operator has the structure of the Dirac equation if and only if its step is palindromic. A palindromic walk has a mass gap, in which bound states can live, in any number of dimensions.

Their numerical tests, run as classical simulations of the circuits, support the construction: hydrogen orbitals up to n = 3 with energies within 3% of the exact values (26 qubits); photon emission from hydrogen with probability 0.375 against 0.369 from the Dirac equation (24 qubits); the helium spin-singlet ground state with 2.0% energy error (28 qubits); and H₂⁺ in a strong laser pulse with ionisation and dissociation within 3% of a conventional calculation (32 qubits). The resource scaling is favourable in one direction: the number of qubits grows linearly with the number of particles, and the number of gates per time step quadratically, while a classical simulation of the same state grows exponentially.

The structural result, however, is proved under a restriction that the numerical tests do not remove: one mass operator. The "if and only if" statement is a statement about a single-particle walk with a single mass rotation per step. The helium test includes electron–electron repulsion at the level of the circuit, but it does not extend the necessity-and-sufficiency proof to the interacting two-electron case. The question left open is therefore precise and narrow:

> Does the palindromic condition remain necessary and sufficient for Dirac structure once electron–electron interaction is present as a genuine two-body term, rather than as an external potential?

This paper addresses that question. It does not propose a new quantum walk. It does not claim hardware implementation. It does not claim noise resilience. Its contribution, if any, is a falsifiable test of whether a proved structural condition survives the transition from one particle to two interacting particles.

The test system is helium. Helium is the minimal system in which electron–electron repulsion is unavoidable, its ground state is a spin singlet, and its exact non-relativistic energy is known. If the palindromic condition fails for helium, it cannot be a general structural principle for interacting systems. If it survives for helium, the result is evidence — not proof — that the condition may generalise, and the precise limits of that evidence are stated in Section 7.

---

## 3. Research Question and Falsification Criteria

### 3.1 Research question

**RQ:** In a Dirac quantum walk with electron–electron interaction, is the palindromic ordering of one time step still necessary and sufficient for the walk to possess the structure of the Dirac equation and to support bound states?

The question is deliberately split into its two directions, because they can fail independently:

- **(Q-nec) Necessity:** Does every walk that exhibits Dirac structure and bound states in the interacting case have a palindromic step?
- **(Q-suf) Sufficiency:** Does every palindromic walk in the interacting case exhibit Dirac structure and bound states?

A positive answer to both is required to sustain the "if and only if" claim. A negative answer to either is a result.

### 3.2 Hypotheses

**H₁ (palindrome survives interaction):** For the two-electron helium walk with electron–electron repulsion, the palindromic condition remains necessary and sufficient for Dirac structure and bound states, within the numerical tolerance fixed in Section 5.

**H₀ (palindrome does not survive interaction unchanged):** At least one direction fails: either a non-palindromic ordering reproduces Dirac structure and bound states within tolerance (necessity fails), or a palindromic ordering fails to do so within tolerance (sufficiency fails).

H₁ and H₀ are exhaustive within the frozen protocol. There is no third outcome of the form "the condition approximately holds" unless "approximately" is defined by the tolerance fixed before computation.

### 3.3 Falsification criteria (frozen before computation)

Let ε be the numerical tolerance fixed in Section 5. Let E_ref be the reference helium ground-state energy and let E(Π) be the ground-state energy obtained from walk ordering Π.

**F-nec (necessity falsified):** There exists a non-palindromic ordering Π_non such that:

- (i) |E(Π_non) − E_ref| / |E_ref| ≤ ε, and
- (ii) the walk exhibits the Dirac structural signature defined in Section 4 (mass gap + bound-state support) within the same tolerance.

If F-nec is satisfied, H₁ is rejected on the necessity direction. No redefinition of "palindromic" after seeing the result is permitted.

**F-suf (sufficiency falsified):** There exists a palindromic ordering Π_pal such that:

- (i) |E(Π_pal) − E_ref| / |E_ref| > ε, or
- (ii) the walk fails the Dirac structural signature of Section 4,

and the failure is not attributable to a documented numerical artefact (grid resolution, truncation, or convergence failure) under the checks of Section 5.

If F-suf is satisfied, H₁ is rejected on the sufficiency direction.

**F-none (H₁ survives):** Neither F-nec nor F-suf is satisfied across all tested orderings. In that case H₁ survives — it is not proved. Survival means: within the tested orderings, the frozen tolerance, and the helium system, the palindromic condition behaved as necessary and sufficient. Generalisation to larger systems is not claimed.

### 3.4 What counts as a result

- Rejection of necessity alone is a publishable result.
- Rejection of sufficiency alone is a publishable result.
- Survival of H₁ for helium is a publishable result, with scope limited to helium.
- A numerical failure that cannot be separated from a grid or convergence artefact is not a result. It is recorded as inconclusive for that ordering, and the ordering is retested under the Section 5 checks before any verdict is issued.

### 3.5 Non-claims

This paper does not claim:

- hardware implementation on a real quantum device;
- noise resilience, error correction, or fault tolerance;
- generalisation to molecules larger than helium, or to H₂⁺ with moving nuclei;
- that a surviving H₁ for helium constitutes a proof for interacting systems in general;
- that a rejected H₁ invalidates the original single-mass-operator theorem, which remains intact within its own scope.

---

## 4. Model

### 4.1 Helium Hamiltonian

The test system is helium in the Born–Oppenheimer approximation with a fixed nucleus of charge Z = 2. The non-relativistic Hamiltonian is

```

H = Σ_{i=1}^{2} ( p_i² / 2m − Z e² / (4π ε_0 |r_i|) ) + e² / (4π ε_0 |r_1 − r_2|)

```

The three terms have distinct roles in the walk, and the distinction matters for the research question:

- **Kinetic term.** Implemented by the free Dirac walk. This is the term for which the original palindromic theorem is proved.
- **Nuclear attraction.** A one-body external potential. It does not couple the two electrons to each other. It is already present, in effect, in the hydrogen tests of the original work.
- **Electron–electron repulsion.** A genuine two-body term. It couples the coordinates of the two electrons and cannot be absorbed into a one-body potential without approximation. This is the only term that takes the problem outside the scope of the original theorem.

The Dirac form of the problem is obtained by replacing each non-relativistic kinetic term with a Dirac kinetic operator acting on a four-component spinor. The walk discretises this Dirac dynamics on a lattice. The research question is therefore not about whether helium can be simulated at all — it can, approximately, by many methods — but about whether the palindromic ordering condition retains its necessary-and-sufficient status once the two-body term is present.

### 4.2 Lattice representation

Each electron is represented by a spinor on a three-dimensional cubic lattice with spacing a and N points per dimension. The two-electron state lives on the product lattice. The total number of position configurations is N⁶ before spin, which is the reason the lattice sizes in Section 5 must be frozen in advance: the Hilbert space grows fast, and post-hoc reduction of N to rescue a failing ordering is not permitted.

One discrete time step is a product of elementary operations. We denote the elementary operations as follows:

- **X, Y, Z:** shift-and-coin operations along the three spatial axes. Each moves the spinor amplitude along one lattice direction and mixes spinor components.
- **Θ:** the mass rotation. In the original single-particle construction there is exactly one mass operator per step, and its position inside the step is what the palindrome constrains.
- **V_nuc:** the nuclear-attraction phase, diagonal in position, applied to each electron separately.
- **V_ee:** the electron–electron repulsion phase, diagonal in the joint position of the two electrons, depending on |r_1 − r_2|.

The full step is a product of these operations in a specified order. The ordering is the object under test.

### 4.3 The palindromic step and its competitors

The reference palindromic step, following the original construction, has the form

```

U_pal = X Y Z Θ Z Y X · V_nuc · V_ee

```

up to the placement convention for the potential phases fixed in Section 5. The defining property is that the sequence X, Y, Z, Θ, Z, Y, X reads the same forwards and backwards. The potential phases are diagonal in position; their placement relative to the kinetic palindrome is fixed once, before computation, and is the same for every ordering tested, so that differences between orderings cannot be attributed to a shift in potential placement.

The competitor orderings are chosen to test necessity and sufficiency separately:

**Palindromic orderings (sufficiency test set):**

- **P1 — canonical palindrome:** XYZ Θ ZYX.
- **P2 — reversed-axis palindrome:** ZYX Θ XYZ. Palindromic, but with the axis order reversed. If sufficiency holds, P2 must also succeed. If P2 fails while P1 succeeds, sufficiency fails in its strong form (all palindromes), even if one palindrome happens to work.
- **P3 — permuted-axis palindrome:** XZY Θ YZX. A third palindrome with a different axis permutation.

**Non-palindromic orderings (necessity test set):**

- **N1 — cyclic shift:** YZX Θ XYZ. The same operations, but the sequence is not symmetric. This is the minimal violation of the palindrome: it preserves the multiset of operations and changes only their order.
- **N2 — reversed half-step:** ZYX Θ ZYX. The second half repeats the first half in the same direction instead of mirroring it.
- **N3 — mass at the edge:** Θ XYZ ZYX. The mass rotation is moved outside the symmetric core. This tests whether the palindrome property belongs to the full step or specifically to the placement of Θ inside a symmetric envelope.

All six orderings use the same operations, the same lattice, the same potentials, and the same number of elementary gates per step. They differ only in ordering. Any difference in outcome is therefore attributable to ordering, not to resources.

### 4.4 Dirac structural signature

Energy agreement alone does not establish Dirac structure. A walk could reproduce an energy by accident, or by effectively simulating a non-relativistic problem, without possessing the Dirac structure the theorem concerns. The verdict therefore requires a structural signature with two components, both of which must be satisfied:

- **(S1) Mass gap.** The single-particle dispersion of the walk, computed with V_nuc = V_ee = 0, exhibits a gap at zero momentum. The gap must be present and must scale with the mass parameter as specified in the frozen protocol of Section 5. A gapless walk fails S1 regardless of its energy.
- **(S2) Bound-state support.** With the full helium Hamiltonian, the walk supports a normalisable bound state: the ground-state density decays with distance from the nucleus, and the ground-state energy lies below the continuum threshold (the energy of He⁺ plus a free electron). A walk whose lowest state is delocalised, or whose energy lies above threshold, fails S2 even if its energy is numerically close to the reference.

An ordering passes the structural test only if it satisfies both S1 and S2. This two-component signature is what makes the falsification criteria of Section 3 operational: F-nec requires a non-palindromic ordering to satisfy both S1 and S2, not merely to match an energy number.

### 4.5 What the model deliberately excludes

- **Moving nuclei.** The nucleus is fixed. The H₂⁺ test of the original work includes moving nuclei; helium with a fixed nucleus is a stricter test of the interaction term in isolation, because nuclear motion cannot be invoked to explain a failure or a success.
- **Spin–orbit coupling beyond the Dirac kinetic term.** No additional relativistic corrections are added. The Dirac structure under test is the one generated by the walk itself.
- **Noise and decoherence.** The walk is unitary. Open-system effects are a separate research question, listed in Section 8, and are not mixed into this test. A failure here is a failure of the ordering condition in the ideal case, which is stronger than a failure under noise.
- **Larger systems.** No claim is made about lithium, beryllium, or molecules. Helium is the test; generalisation is an open question, not a conclusion.

---

## 5. Numerical Protocol

### 5.1 Purpose of this section

This section freezes every numerical choice before any computation is run. Its function is to make the falsification criteria of Section 3 operational and to prevent post-hoc rescue: no lattice size, tolerance, ordering, or convergence criterion may be changed after seeing a result. If a choice in this section turns out to be inadequate, the inadequacy is recorded and the protocol is revised as a new version — the old results are not re-interpreted under the new rules.

### 5.2 Lattice and Hilbert space

- **Lattice geometry:** three-dimensional cubic lattice, N = 16 points per dimension per electron.
- **Lattice spacing:** a = 0.25 atomic units (a.u.). The physical extent per dimension is therefore N · a = 4.0 a.u., sufficient to contain the helium ground-state density, whose characteristic radius is of order 0.6 a.u.
- **Boundary conditions:** open (hard-wall) boundaries. Periodic boundaries are excluded because they would introduce spurious image interactions through V_ee across the boundary.
- **Spinor dimension:** 4 components per electron, hence 16 components for the two-electron spinor.
- **Position configurations:** 16⁶ = 16,777,216 before spin. The full state vector has 16 × 16,777,216 = 268,435,456 complex amplitudes.

This size is at the upper edge of what is tractable in classical simulation with sparse methods, which is deliberate: the lattice is large enough that a bound state is not an artefact of confinement by a small box, and small enough that the computation can be completed and independently repeated.

**Box-confinement check (mandatory).** Before any verdict is issued, the ground-state density at the lattice boundary must be below 10⁻⁶ of its peak value. If it is not, the box is confining the state, the result for that ordering is recorded as inconclusive, and the protocol is revised to N = 20 as a new version. A confined state is never counted as a bound state.

### 5.3 Qubit count

The lattice representation maps to qubits as follows:

- **Position of one electron in one dimension:** log₂(16) = 4 qubits. Three dimensions: 12 qubits per electron. Two electrons: 24 qubits.
- **Spinor components:** log₂(16) = 4 qubits.
- **Total:** 28 qubits, matching the 28-qubit helium test of the original work.

This match is intentional: it makes the present results directly comparable to the original helium computation, with the ordering as the only changed variable.

### 5.4 Tolerance

The numerical tolerance is frozen as:

```

ε = 0.03  (3%)

```

This is the same tolerance as the original work's helium energy error (2.0%) and hydrogen energy agreement (within 3%). The choice is deliberate: an ordering is not required to beat the original accuracy; it is required to match the accuracy the original construction itself achieved. A stricter tolerance imposed after seeing results would be post-hoc. A looser tolerance would make falsification meaningless.

The tolerance applies identically to:

- the relative ground-state energy error |E(Π) − E_ref| / |E_ref|;
- the mass-gap scaling check of S1 (Section 4.4): the measured gap must agree with the predicted mass-parameter scaling within 3%;
- the bound-state decay check of S2: the fitted exponential decay length must agree with the reference value within 3%.

**Reference energy.** E_ref = −2.9037 a.u., the exact non-relativistic helium ground-state energy. Relativistic corrections to the helium ground state are of order 10⁻⁴ a.u. and are smaller than the frozen tolerance; they are therefore neglected, and this neglect is recorded here rather than discovered later.

### 5.5 Time evolution and ground-state extraction

- **Time-step size:** Δt = 0.05 a.u. This is small enough that Trotter-type splitting error between the kinetic palindrome and the potential phases is below the frozen tolerance, as verified by the convergence check below.
- **Propagation:** unitary evolution under the walk step U(Π) for each ordering Π.
- **Ground-state extraction:** imaginary-time projection applied to a fixed initial state. The initial state is the same for all six orderings: a symmetric product of hydrogenic 1s orbitals with Z = 2, projected onto the spin-singlet sector.
- **Projection steps:** T = 2000 steps of imaginary-time evolution, i.e. total imaginary time 100 a.u. Convergence is declared when the energy change over the last 200 steps is below 10⁻⁵ a.u.

**Singlet projection (mandatory).** The initial state and every intermediate state are projected onto the spin-singlet sector. This is not a physical assumption; it is a statement of which state is being computed. The helium ground state is a singlet. A computation that drifts into the triplet sector is computing a different state, and its energy is not comparable to E_ref.

### 5.6 Convergence checks (all mandatory, all before verdict)

Each ordering must pass all four checks before its energy is admitted as evidence:

1. **Time-step convergence.** The computation is repeated at Δt = 0.025 a.u. The ground-state energy must change by less than 0.5%. If it changes by more, the Δt = 0.05 result is discarded and the finer step becomes the protocol (new version).
2. **Projection-length convergence.** The computation is repeated with T = 3000 steps. The energy must change by less than 10⁻⁴ a.u. Otherwise the state has not converged and the result is inconclusive.
3. **Initial-state independence.** The computation is repeated from a second initial state (hydrogenic 1s with Z = 1.5, same singlet projection). The converged energy must agree within 0.5%. Otherwise the projection is landing in different states and the result is inconclusive.
4. **Grid-resolution spot check.** One ordering (P1) is recomputed at N = 20, a = 0.20 a.u. (same physical extent, finer resolution). The energy must agree within 1%. This check guards against lattice artefacts. It is run once, on P1 only, to bound cost; if it fails, the entire protocol is revised.

A failure of any check for a given ordering makes that ordering **inconclusive**, not falsified. Inconclusive is a third verdict, distinct from pass and fail, and it blocks any claim about that ordering until the check is resolved.

### 5.7 Seeds and repetitions

The computation is deterministic given the initial state and the ordering: there is no stochastic sampling in the walk itself. Repetition therefore takes the form of the convergence checks above, not random seeds. However, two numerical components involve iterative solvers, and their starting points are varied:

- **Solver restarts:** each ordering is run from 3 distinct solver initialisations (the two initial states of check 3, plus a randomised-phase variant of the first). All 3 must converge to the same energy within 0.5%, or the ordering is inconclusive.

No random seed is used to select orderings, tolerances, or lattice sizes. Nothing in this protocol is tuned to make an ordering pass.

### 5.8 Computational cost estimate

The state vector has 2.7 × 10⁸ complex amplitudes (≈ 4.3 GB in double precision). Each walk step applies sparse shift, coin, mass, and diagonal phase operations. Estimated cost per ordering: 2000 projection steps × (6 orderings × convergence repeats) — feasible on a workstation with ≥ 32 GB RAM using sparse matrix–vector products, or on a small cluster node. The cost is recorded here so that a decision to reduce N mid-computation for convenience is recognisable as a protocol violation, not an optimisation.

### 5.9 Recording rules

For each ordering, the following are recorded in the laboratory notebook before any interpretation:

- the ordering string (e.g. XYZ Θ ZYX);
- the converged energy and its convergence history;
- the four convergence checks (pass / fail / inconclusive);
- the S1 gap measurement and the S2 decay fit;
- the box-confinement check value.

Interpretation (pass / fail / inconclusive per Section 3.3) is applied only after all six orderings have complete records. No verdict is issued on a single ordering while others are still running.

---

## 6. Results

**Structure only. All tables are empty by design. They will be filled after computation, under the frozen protocol of Section 5. No table is designed to favour any outcome.**

### 6.1 Reading guide

This section reports, in order: convergence, energies, structural signature, and verdict. Each subsection has exactly one job, and no subsection interprets results that belong to a later one. Convergence (6.2) is reported before energies (6.3) so that no energy is read before it is known to be converged. The structural signature (6.4) is reported before the verdict (6.5) so that the verdict is seen to follow from the signature, not from the energy alone.

An ordering that fails any convergence check of Section 5.6 is marked inconclusive in every table of this section. It is not assigned an energy verdict, and it is not counted for or against H₁.

### 6.2 Convergence

**Table 1 — Convergence checks per ordering.** One row per ordering (P1, P2, P3, N1, N2, N3). Each check is reported as pass / fail / inconclusive, with the measured value, not only the verdict.

| Ordering | Δt convergence (energy change, %) | Projection-length convergence (energy change, a.u.) | Initial-state independence (energy change, %) | Solver-restart agreement (max spread, %) | Box-confinement check (boundary / peak density) | Overall |
| --- | --- | --- | --- | --- | --- | --- |
| P1 |  |  |  |  |  |  |
| P2 |  |  |  |  |  |  |
| P3 |  |  |  |  |  |  |
| N1 |  |  |  |  |  |  |
| N2 |  |  |  |  |  |  |
| N3 |  |  |  |  |  |  |

Thresholds (frozen, Section 5): Δt check < 0.5%; projection-length check < 10⁻⁴ a.u.; initial-state independence < 0.5%; solver-restart agreement < 0.5%; box-confinement ratio < 10⁻⁶.

**Table 2 — Grid-resolution spot check (P1 only).** One row: N = 16 vs N = 20 at fixed physical extent. Reported as the two energies and their relative difference. Threshold: < 1%. If this check fails, the protocol is revised as a new version and no verdict is issued under the present version.

| Quantity | N = 16, a = 0.25 | N = 20, a = 0.20 | Relative difference |
| --- | --- | --- | --- |
| P1 ground-state energy (a.u.) |  |  |  |

### 6.3 Energies

**Table 3 — Ground-state energies per ordering.** Reference energy E_ref = −2.9037 a.u. Relative error is computed against E_ref. The tolerance is ε = 3% (frozen). An ordering is within tolerance only if its convergence status in Table 1 is pass on all checks.

| Ordering | Palindromic? | Energy (a.u.) | Relative error vs E_ref (%) | Within ε? |
| --- | --- | --- | --- | --- |
| P1 | Yes |  |  |  |
| P2 | Yes |  |  |  |
| P3 | Yes |  |  |  |
| N1 | No |  |  |  |
| N2 | No |  |  |  |
| N3 | No |  |  |  |

No ordering is ranked. The table is not a leaderboard: the research question is about necessity and sufficiency, not about which ordering is "best". A non-palindromic ordering with a smaller error than a palindromic one is not a better result — it is a falsification of necessity, and it is reported as such in Section 6.5.

### 6.4 Structural signature

**Table 4 — Dirac structural signature per ordering.** Both components (S1, S2) must be satisfied for the ordering to pass. S1 is measured with potentials off; S2 with the full helium Hamiltonian.

| Ordering | S1: Mass gap present? | S1: Gap scaling within 3%? | S2: Bound state (density decays)? | S2: Energy below He⁺ + free-electron threshold? | Structural pass (S1 ∧ S2)? |
| --- | --- | --- | --- | --- | --- |
| P1 |  |  |  |  |  |
| P2 |  |  |  |  |  |
| P3 |  |  |  |  |  |
| N1 |  |  |  |  |  |
| N2 |  |  |  |  |  |
| N3 |  |  |  |  |  |

**Figure 1 (planned)** — Ground-state density profiles. One panel per ordering, or one panel with six curves if legible: radial density against distance from the nucleus, on a logarithmic scale, with the reference hydrogenic decay shown for comparison. A bound state appears as a decaying curve; a delocalised state appears as a flat curve that does not decay. The figure is evidence for S2, not decoration: a reader must be able to see, from this figure alone, which orderings support bound states.

**Figure 2 (planned)** — Single-particle dispersion. Dispersion curves with potentials off, one per ordering, showing the presence or absence of a mass gap at zero momentum. This is the evidence for S1.

### 6.5 Verdict

**Table 5 — Falsification verdict.** This table is filled only after Tables 1–4 are complete. It applies the criteria of Section 3.3 mechanically: no new judgement is introduced at this stage.

| Criterion | Condition | Satisfied? | Orderings involved |
| --- | --- | --- | --- |
| F-nec | A non-palindromic ordering satisfies S1 ∧ S2 and is within ε |  |  |
| F-suf | A palindromic ordering fails S1 ∧ S2 or exceeds ε, with no numerical artefact |  |  |
| F-none | Neither F-nec nor F-suf satisfied |  |  |

**Possible outcomes (exhaustive):**

- **Outcome A — Necessity falsified.** At least one non-palindromic ordering passes everything. H₁ is rejected on the necessity direction. The paper's conclusion is: the palindrome is sufficient (if all palindromes pass) but not necessary for interacting systems.
- **Outcome B — Sufficiency falsified.** At least one palindromic ordering fails. H₁ is rejected on the sufficiency direction. The paper's conclusion is: the palindrome is not sufficient for interacting systems, whether or not it is necessary.
- **Outcome C — Both falsified.** At least one non-palindromic ordering passes and at least one palindromic ordering fails. H₁ is rejected on both directions. The paper's conclusion is: the palindrome condition does not survive interaction in either direction.
- **Outcome D — H₁ survives.** All palindromic orderings pass, all non-palindromic orderings fail, all convergence checks pass. H₁ survives — it is not proved. The paper's conclusion is scoped to helium, the tested orderings, and the frozen tolerance.

Outcomes A, B, C, and D are all publishable. There is no outcome in which the paper "fails". A computation that cannot be completed, or in which every ordering is inconclusive, is the only non-result — and it is reported as such, not reinterpreted.

### 6.6 Negative-result reporting

If any falsification criterion is satisfied, the falsifying ordering is reported in full: its ordering string, its energy, its structural measurements, and its convergence record. The falsification is not buried in an appendix or softened in the discussion. A reader who disagrees with the verdict must be able to point to the exact row of the exact table where the disagreement lies.

If H₁ survives, the same standard applies in reverse: the non-palindromic orderings that failed are reported in full, so that a reader who suspects the test was too weak can see exactly how they failed — by how much, and on which component.

---

## 7. Discussion

### 7.1 What each outcome would mean

**If Outcome A (necessity falsified).** The palindrome is sufficient but not necessary for interacting systems. The most important consequence is conceptual: the "if and only if" form of the original theorem does not extend to the interacting case, even though the "if" direction does. The practical consequence is liberating: circuit designers are not constrained to palindromic orderings for interacting systems, and a search over orderings may find shorter or shallower circuits that achieve the same physics. The paper would then ask — not answer — whether the successful non-palindromic orderings share a weaker structural property that replaces the palindrome. That weaker property, if it exists, is the subject of a follow-up paper, not a speculation in this one.

**If Outcome B (sufficiency falsified).** The palindrome is not sufficient for interacting systems. This is the most consequential outcome, because it limits the original construction itself: a palindrome that works for one particle cannot be assumed to work for two interacting particles. The failure would need to be characterised precisely — which palindromic ordering failed, on which component (S1 or S2), and by how much — because different failure modes point to different causes. A failure on S1 (no mass gap) suggests the interaction disrupts the single-particle Dirac structure itself. A failure on S2 (no bound state) with S1 intact suggests the Dirac structure survives but the binding mechanism does not. The paper reports the failure mode; it does not guess the cause beyond what the data show.

**If Outcome C (both falsified).** The palindrome condition does not survive interaction in either direction. The original theorem remains intact within its own scope (one mass operator, single particle), and this paper's contribution is to establish that scope as a hard boundary: the theorem is a single-particle result, and interacting systems require a different structural principle. This outcome would be the strongest form of the paper's contribution, because it converts a scope limitation that was implicit in the original work into an established empirical boundary.

**If Outcome D (H₁ survives).** The palindrome behaves as necessary and sufficient for helium, within the tested orderings and the frozen tolerance. This outcome extends the evidence for the palindromic principle to the simplest interacting system. It does not prove the principle for interacting systems in general. The discussion must resist the temptation to generalise: helium is one system, six orderings are six orderings, and 3% is 3%. The correct conclusion is narrow — "for helium, under this protocol, the palindrome survived" — and the paper's value lies in having tested the claim at all, with a protocol that could have falsified it.

### 7.2 What the results cannot show

Regardless of outcome, the results cannot show:

- That any ordering is "physically correct" in an absolute sense. All orderings are discretisations. The verdict is about which discretisations preserve Dirac structure and binding, not about which one nature uses.
- That a surviving H₁ generalises to molecules. Helium has two electrons and a fixed nucleus. H₂⁺ has moving nuclei; lithium has three electrons and shell structure. Each is a separate test, and none is implied by helium.
- That a falsified H₁ invalidates the original theorem. The original theorem is about one mass operator and a single particle. A failure in the interacting case narrows its applicability; it does not refute it within its own scope. Any reading of this paper as a refutation of Kerstan and Hegemann would be a misreading, and the authors state so explicitly.
- Anything about hardware. The walk is unitary and ideal. A falsification here is a falsification in the ideal case, which is stronger than a hardware failure — but it says nothing about which ordering would perform best on a noisy device. That is a separate question (Section 8).

### 7.3 The role of the 3% tolerance

The frozen tolerance of 3% deserves an explicit discussion, because it is the most likely target of a critical reader. Three percent is loose by the standards of quantum chemistry, where chemical accuracy is roughly 0.0016 a.u. (≈ 0.05% of the helium ground-state energy). It is the right tolerance here for one reason: the question is structural, not chemical. The question is whether an ordering preserves Dirac structure and binding, not whether it achieves chemical accuracy. An ordering that reproduces the helium energy to 3% and supports a bound state has passed the structural test; an ordering that achieves 0.1% by a mechanism that has no mass gap has failed it, however accurate its number.

A follow-up study with a tighter tolerance would be a different paper with a different question — "how accurately can palindromic walks reproduce helium?" — and it would be welcome. It would not supersede this one, because it would answer a different question.

### 7.4 Comparison with the original helium result

The original work reports a helium ground-state energy error of 2.0% for a palindromic ordering. The present protocol must reproduce a comparable result for at least P1 (the canonical palindrome) if the protocol is correctly implemented. This is an internal validation check, not a result:

- If P1 reproduces an error within 3%, the protocol is consistent with the original work, and the comparison across orderings is meaningful.
- If P1 fails to reproduce an error within 3%, the protocol is inconsistent with the original work, and no verdict is issued. The discrepancy is investigated as a protocol error (lattice, potential placement, singlet projection) before any ordering is judged.

This check protects the original authors as much as it protects this paper: a protocol that cannot reproduce their published result has no standing to judge orderings against it.

---

## 8. Non-claims and Open Questions

### 8.1 Non-claims

This paper does not claim:

- hardware implementation on a real quantum device;
- noise resilience, error correction, or fault tolerance;
- generalisation to lithium, beryllium, molecules, or systems with moving nuclei;
- chemical accuracy for any ordering;
- that a surviving H₁ for helium constitutes a proof for interacting systems in general;
- that a rejected H₁ invalidates the original single-particle theorem;
- any new quantum walk, new algorithm, or new simulation method.

### 8.2 Open questions

Each open question below is an independent research opportunity, not a commitment and not a claim.

- **OQ1 — Weaker structural principle.** If necessity is falsified (Outcome A or C), is there a weaker ordering condition — strictly weaker than the palindrome — that is necessary and sufficient for interacting systems? The successful non-palindromic orderings of this paper are the data such a search would start from.
- **OQ2 — Three electrons.** Does the verdict for helium extend to lithium? Lithium introduces a third electron, a second shell, and the Pauli principle in a form helium does not test.
- **OQ3 — Moving nuclei.** Does the verdict survive when the nucleus moves, as in the H₂⁺ test of the original work? Nuclear motion introduces a new dynamical coupling that could interact with the ordering condition.
- **OQ4 — Noise.** Does the palindromic condition survive amplitude damping, depolarising noise, or gate errors? A condition that holds ideally but collapses under realistic noise has limited practical value, and the threshold at which it collapses is a measurable quantity.
- **OQ5 — Circuit cost.** Among orderings that pass the structural test, which has the lowest gate count and shallowest depth? If a non-palindromic ordering passes and is cheaper, the palindrome is not only unnecessary but costly — a practical finding with direct circuit-design implications.
- **OQ6 — Tighter tolerance.** At chemical accuracy (∼ 0.05%), do the surviving orderings still pass? The structural question of this paper and the accuracy question are distinct, and OQ6 is the accuracy question stated properly.

---

## 9. References

**Draft v0.1 — to be completed after computation. Only works the argument uses will be listed. No padding.**

- Kerstan, S. F. and Hegemann, N. *Palindromic Dirac Walks: Quantum Circuits for Atoms and Molecules.* arXiv:2612.37606 (22 December 2026). — The theorem, the construction, and the reference numerical tests.
- [Reference helium ground-state energy, −2.9037 a.u. — exact source to be inserted.]
- [Dirac equation on a lattice / Dirac quantum walks — foundational references to be inserted, limited to works cited in Section 2.]
- [Numerical methods: imaginary-time projection, sparse lattice simulation — references to be inserted if the argument relies on them.]

**Reference policy:** a work is listed only if the argument cites it. The list will remain short.

---

**End of Draft v0.1**
