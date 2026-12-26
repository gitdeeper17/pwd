\newpage

# Appendix A: Notation {-}

**Table S1.** Symbols used in the paper.

| Symbol | Meaning |
|---|---|
| $X,\,Y,\,Z$ | Shift-and-coin operations along the three axes |
| $\Theta$ | Mass rotation (one per step) |
| $V_{\mathrm{nuc}}$ | Nuclear-attraction phase, one-body |
| $V_{ee}$ | Electron--electron repulsion phase, two-body |
| $U(\Pi)$ | Walk step for ordering $\Pi$ |
| P1, P2, P3 | Palindromic orderings |
| N1, N2, N3 | Non-palindromic orderings |
| S1, S2 | Mass-gap and bound-state components of the signature |
| $\varepsilon$ | Frozen tolerance, 0.03 |
| $E_{\mathrm{ref}}$ | Reference energy, $-2.9037$ a.u. |
| $N,\ a$ | Lattice points per dimension, spacing |
| $\Delta t,\ T$ | Time step, number of projection steps |
| F-nec, F-suf, F-none | Falsification criteria |
| $H_1,\ H_0$ | Hypotheses |
```{=latex}
\addtocounter{table}{-1}
```

# Appendix B: The Six Orderings Written Out {-}

**Table S2.** The six orderings and their palindrome property.

| Ordering | Sequence | Mirror of first three | Palindromic |
|---|---|---|---|
| P1 | X Y Z $\Theta$ Z Y X | Z Y X | yes |
| P2 | Z Y X $\Theta$ X Y Z | X Y Z | yes |
| P3 | X Z Y $\Theta$ Y Z X | Y Z X | yes |
| N1 | Y Z X $\Theta$ X Y Z | X Z Y | no |
| N2 | Z Y X $\Theta$ Z Y X | X Y Z | no |
| N3 | $\Theta$ X Y Z Z Y X | (mass not at centre) | no |
```{=latex}
\addtocounter{table}{-1}
```

For P1 to P3 the last three letters equal the mirror of the first three, and $\Theta$ is at the centre. For N1 and N2 the last three letters differ from that mirror. In N3 the mass rotation is at the first position, so the sequence cannot be its own reverse. All six use the same multiset of seven operations.

# Appendix C: Checklist of Frozen Choices {-}

**Table S3.** Choices fixed in this version.

| Choice | Fixed value | Section |
|---|---|---|
| Orderings | P1, P2, P3, N1, N2, N3 | 4.3 |
| Signature | S1 and S2, both required | 4.4 |
| Tolerance | 3% on energy, gap scaling, decay length | 5.4 |
| Lattice | $N=16$, $a=0.25$ a.u. | 5.2 |
| Boundary | open, hard wall | 5.2 |
| Time step and projection | 0.05 a.u., 2000 steps | 5.5 |
| Convergence checks | four, all mandatory | 5.6 |
| Verdicts | pass, fail, inconclusive | 5.6 |
| Outcomes | A, B, C, D | 6.5 |
```{=latex}
\addtocounter{table}{-1}
```

# Appendix D: Glossary {-}

**Dirac structure.** In this paper, the two-component signature S1 and S2 of Section 4.4.

**Inconclusive.** The verdict for an ordering that fails a convergence check. It is neither pass nor fail and blocks any claim about that ordering.

**Mass gap.** A gap at zero momentum in the potential-free dispersion.

**Palindromic step.** A step whose sequence of operations reads the same forwards and backwards.

**Singlet projection.** Restriction of the state to the spin-singlet sector, as required for the helium ground state.

**Frozen.** Fixed before computation and not changeable without a new protocol version.

# Appendix E: Figure Index {-}

**Table S4.** Figures and their nature.

| Figure | Content | Nature |
|---|---|---|
| 1 | Scope of the original theorem and of this test | conceptual |
| 2 | Falsification tests and outcomes A to D | conceptual |
| 3 | Terms of the Hamiltonian | conceptual |
| 4 | The six orderings | defined by the protocol |
| 5 | Dirac dispersion, S1 criterion | schematic, continuum formula |
| 6 | Protocol flow | defined by the protocol |
| 7 | Lattice slice | geometry of the frozen lattice |
| 8 | Counting of orderings | derived |
| 9 | Box-confinement estimate | derived, prefactor-free |
```{=latex}
\addtocounter{table}{-1}
```

No figure contains computed data from the walk.

# Appendix F: Reader's Questions {-}

**Why is there no numerical result?** Version 0.1 freezes the question and the protocol. Reporting a result from a reduced or exploratory run would present as evidence a computation that the protocol has not admitted, and it would give a reader a number to anchor on before the checks of Section 5.6 exist. Results appear only under a frozen protocol.

**Why six orderings and not all 630?** Each ordering is a full computation on a lattice with $2.7\times10^{8}$ amplitudes. The design samples the two classes with three orderings each, chosen to probe distinct properties (Section 4.7), and states the coverage honestly (Section 9.1).

**Why is a failure of a palindromic ordering treated more strictly than a success of a non-palindromic one?** A success is a positive observation that a specific ordering met all criteria. A failure can have many causes, so F-suf requires that it not be attributable to a documented numerical artefact.

**Does a surviving $H_1$ prove the palindrome principle?** No. It means that within helium, the six orderings and the frozen tolerance the palindrome behaved as necessary and sufficient.

**Does a falsified $H_1$ refute the original theorem?** No. The original theorem concerns one particle and one mass operator, and it remains intact within that scope.

**Why a mass gap in the signature?** Without a gap there is no energy range in which a bound state can lie below a continuum threshold. A match of the energy alone could arise from a walk with no Dirac structure.

**What is the meaning of "inconclusive for all orderings"?** It is a statement about the numerical setup, for example the box, and not about the palindrome. It is reported as a non-result.
