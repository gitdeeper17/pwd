# pwd — Palindromic Dirac Walks

**DOI:** [10.5281/zenodo.25630199](https://doi.org/10.5281/zenodo.25630199)

**Status:** Draft v0.6 — Termux done. N=16 on workstation. No Section 6 results.

**Research question:** Does the palindromic ordering condition remain necessary and sufficient for Dirac structure and bound states once electron–electron interaction is present as a genuine two-body term?

## Test system

Helium (two electrons, fixed nucleus Z=2).

## Hypotheses

- **H₁:** palindrome survives interaction (necessary and sufficient).
- **H₀:** at least one direction fails (necessity or sufficiency).

## Falsification criteria

- **F-nec:** non-palindromic ordering passes (S1 ∧ S2) and within ε.
- **F-suf:** palindromic ordering fails (S1 ∧ S2) or exceeds ε.
- **F-none:** neither — H₁ survives (scoped to helium).

## Orderings (6)

### Palindromic (sufficiency test)

- **P1:** XYZ Θ ZYX (canonical)
- **P2:** ZYX Θ XYZ (reversed-axis)
- **P3:** XZY Θ YZX (permuted-axis)

### Non-palindromic (necessity test)

- **N1:** YZX Θ XYZ (cyclic shift)
- **N2:** ZYX Θ ZYX (reversed half-step)
- **N3:** Θ XYZ ZYX (mass at edge)

## Protocol (frozen, Section 5)

- Lattice: N=16, a=0.25 a.u., open boundary.
- Qubits: 28 (24 position + 4 spinor).
- Tolerance: ε = 0.03.
- Reference: E_ref = -2.9037 a.u.
- Time step: Δt = 0.05 a.u.
- Projection: T = 2000 steps.
- Singlet: mandatory.

## Contents

- `PROJECT.md` — project overview.
- `paper/v0.1/PAPER_v0.1.md` — full draft (Sections 1–9).
- `records/preregistration.md` — frozen protocol.
- `src/pwd_walks/palindromic_helium.py` — v0.3 (Strang + V_ee).
- `tests/test_palindromic_helium.py` — 18/18 PASS.
- `tests/test_convergence.py` — 3/3 (mechanism, Strang).
- `configs/v0.1.yaml` — frozen configuration.
- `docs/figures/` — 5 placeholder figures.
- `paper/v0.1/figures/` — copies.

## Tests

```bash
pytest tests/test_palindromic_helium.py -v   # 20/20 PASS
pytest tests/test_convergence.py -v         # 3/3 (mechanism)
```

v0.6 changes

· Strang splitting added (_itp_step_strang).
· V_ee in ITP (_apply_vee).
· 21/21 tests PASS + 1 SKIPPED.

Not claimed

· No Section 6 results (needs N=16, workstation).
· No H₁ verdict.
· No analytic proof.
· No Strang optimality claim.

Citation

Baladi, S. (2026). Palindromic Dirac Walks under Electron–Electron Interaction (v0.3) [Draft]. Zenodo. https://doi.org/10.5281/zenodo.25630199

License

MIT (code) + CC BY 4.0 (documentation).
