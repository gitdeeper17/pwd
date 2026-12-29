<div align="center">

# Palindromic Dirac Walks (pwd)

### Does the palindromic condition remain necessary and sufficient for Dirac structure and bound states when electron–electron interaction is present?

*A design paper (v0.1) with a frozen protocol and a closed verification branch. Tables in Section 6 remain deliberately empty.*

[![Version](https://img.shields.io/badge/Version-0.7c.1%20(docs%20correction)-blue)](CHANGELOG.md)
[![Status](https://img.shields.io/badge/Status-Verification%20closed%3B%20P1%20deferred-lightgrey)](#status)
[![PyPI](https://img.shields.io/badge/PyPI-%E2%80%94-lightgrey)](#repositories)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/Code-MIT-green)](LICENSE)
[![License: CC BY 4.0](https://img.shields.io/badge/Docs-CC%20BY%204.0-lightgrey)](https://creativecommons.org/licenses/by/4.0/)
[![Zenodo](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.25630199-brightgreen)](https://doi.org/10.5281/zenodo.25630199)
[![Figshare](https://img.shields.io/badge/Figshare-10.6084%2Fm9.figshare.35497960-blue)](https://doi.org/10.6084/m9.figshare.35497960)
[![OSF](https://img.shields.io/badge/OSF-10.17605%2FOSF.IO%2FTRUWS-orange)](https://doi.org/10.17605/OSF.IO/TRUWS)
[![AsPredicted](https://img.shields.io/badge/AsPredicted-334262-red)](https://aspredicted.org/en49fc.pdf)
[![Paper](https://img.shields.io/badge/paper-PDF-blue)](paper/v0.1/PDW_Dirac_Walks_Paper_v0.1.pdf)

</div>

---

> [!IMPORTANT]
> **Current status: v0.7c.1 — v0.7c verification closed; documentation correction release. P1 deferred.**
>
> - **v0.7**: closed (protocol + frozen reference + analysis).
> - **v0.7b**: closed (chunked ops, N=16 one-step execution gate).
> - **v0.7c**: closed (independent oracle, Gate 0–7 verification).
> - **P1 full run: deferred — not started.**
>
> **Not claimed:** full 2000-step P1 run; equivalence of all six orderings at N=16; long-run stability; any physical conclusion.

## Contents

- [Overview](#overview)
- [Central question](#central-question)
- [Status](#status)
- [Version history](#version-history)
- [Frozen protocol](#frozen-protocol)
- [Amendments](#amendments)
- [Verification (v0.7c)](#verification-v07c)
- [Execution (v0.7b)](#execution-v07b)
- [Decision and closure](#decision-and-closure)
- [Scope](#scope)
- [What is measured vs. what is claimed](#what-is-measured-vs-what-is-claimed)
- [Figures](#figures)
- [Artifacts](#artifacts)
- [Repositories](#repositories)
- [Related projects](#related-projects)
- [Installation and reproduction](#installation-and-reproduction)
- [Repository structure](#repository-structure)
- [What this project does not claim](#what-this-project-does-not-claim)
- [Limitations](#limitations)
- [Citation](#citation)
- [Author](#author)
- [License](#license)

---

## Overview

**Palindromic Dirac Walks (pwd)** tests whether the palindromic ordering condition — the theorem of Kerstan and Hegemann (2026) for a single mass operator — remains necessary and sufficient for Dirac structure and bound states once electron–electron interaction is present as a genuine two-body term.

This is a design paper (v0.1) with a frozen protocol and a closed verification branch (v0.7c). The numerical tables of Section 6 are deliberately empty: **a full N=16 P1 run has not been executed**.

> **Central distinction.** A palindromic walk works for one particle. Whether it works for two interacting particles is the open question.

## Central question

> In a Dirac quantum walk with electron–electron interaction, is the palindromic ordering of one time step still necessary and sufficient for the walk to possess the structure of the Dirac equation and to support bound states?

Split into two directions (they can fail independently):

- **Q-nec (necessity):** Does every walk that exhibits Dirac structure and bound states in the interacting case have a palindromic step?
- **Q-suf (sufficiency):** Does every palindromic walk in the interacting case exhibit Dirac structure and bound states?

A positive answer to both is required to sustain the "if and only if" claim. A negative answer to either is a result.

## Status

| Branch | Commit | Status |
|---|---|---|
| `main` | `d1bb23a` | **v0.7c merged** |
| `v0.7b` | `7b88d79` | **execution — closed** |
| `v0.7c` | `3a3f78a` | **verification — closed** (tag `v0.7c` → `d1bb23a`) |
| `v0.7d-docs` | `a0d74eb` | **documentation correction (v0.7c.1)** |
| **P1 full run** | — | **deferred — not started** |

- **v0.7c — Gate 0–7: PASS.** Gate 0–5: 32/32 tests (N=4,6). Gate 6–7: N=16 (max_abs=0.0, rel_l2=0.0, seeds 600/700).
- **v0.7b — N=16 one-step execution gate: PASS** (chunk=1: 177.93s, peak RSS 8.70 GB, complex128).
- **v0.7b — chunk=2: PASS** (177.13s, peak RSS 8.70 GB). **chunk=1 retained as default**.

## Version history

| Version | Date | Status | DOI |
|---|---|---|---|
| **v0.7c.1** | 2026-12-29 | **Documentation correction release** | Zenodo [10.5281/zenodo.25734891](https://doi.org/10.5281/zenodo.25734891) |
| **v0.7c** | 2026-12-26 | **Verification closed** — P1 deferred | Zenodo [10.5281/zenodo.25630199](https://doi.org/10.5281/zenodo.25630199) (concept: [10.5281/zenodo.25630198](https://doi.org/10.5281/zenodo.25630198)) · Figshare [10.6084/m9.figshare.35497960](https://doi.org/10.6084/m9.figshare.35497960) |
| **v0.7b** | 2026-12-26 | Execution closed — chunk=1 default | — |
| **v0.7** | 2026-12-26 | Energy, analysis, unitary, delta-state test | — |
| **v0.6** | 2026-12-25 | **Frozen reference** — design stage | Zenodo (superseded by v0.7c; concept [10.5281/zenodo.25630198](https://doi.org/10.5281/zenodo.25630198)) |
| v0.5 | 2026-12-25 | `exp(-dt·V)` potentials | — |
| v0.4 | 2026-12-25 | Total energy | — |
| v0.3 | 2026-12-25 | Strang splitting | — |
| v0.2 | 2026-12-25 | V_ee in ITP | — |
| v0.1 | 2026-12-25 | Initial structure + 16 tests | — |

**Configuration:** `configs/v0.1.yaml`

**Publication note:** The scientific closure of v0.7c is dated `2026-12-26` (per `CITATION.cff` and the closure record). The Zenodo publication date is `2026-12-25`. See `records/v0.7c_publication.md` for details.

---

## Frozen protocol

**Status: FROZEN.** The preregistration is at `records/preregistration.md`.

| Parameter | Value |
|---|---|
| Lattice | 3D cubic, N=16 per dimension per electron |
| Lattice spacing | a = 0.25 a.u. |
| Boundary | open (hard-wall) |
| Qubits | 28 (24 position + 4 spinor) |
| Tolerance | ε = 0.03 |
| Reference energy | E_ref = −2.9037 a.u. |
| Time step | Δt = 0.05 a.u. |
| Projection | T = 2000 imaginary-time steps |
| Singlet projection | mandatory |
| Seeds | deterministic |

## Amendments

- **A1** (2026-12-25): `method="strang"`. RK2 (v0.6) archived. `dt=0.05` primary; `dt=0.025` fallback.
- **A2** (2026-12-26): **REVOKED.** Box-confinement threshold stays at frozen `1e-6`. S1/S2 reference values from A2 remain active (per `s4.md:131–136`).

## Verification (v0.7c)

Independent memory-bounded oracle (`tests/oracle_n16.py`, chunk=2, mass explicit, no v0.7b imports) vs `v0.7b` (chunk=1).

| Gate | Test | N | Result |
|---|---|---|---|
| 0 | constants match | — | PASS |
| 1 | initial_state (documented formula) | 4, 6 | PASS |
| 2 | V_ee, potentials | 4, 6 | PASS |
| 3 | X, Y, Z, T single-op | 4, 6 | PASS |
| 4 | six orderings | 4, 6 | PASS |
| 5 | Strang P1, N3 | 4, 6 | PASS |
| 6 | oracle vs v0.7b — 7 ops | 16 | PASS (0.0, 0.0) |
| 7 | oracle vs v0.7b — Strang P1 | 16 | PASS (0.0, 0.0) |

**Gate 0–5:** 32/32 tests. **Gate 6–7:** N=16, seeds 600/700, max_abs=0.0, rel_l2=0.0.

**Record:** `records/v0.7c_freeze.md`, `records/v0.7c_publication.md`, `records/n16_equivalence_gate.md`.

## Execution (v0.7b)

| Metric | chunk=1 | chunk=2 |
|---|---|---|
| success | True | True |
| step (Strang, P1) | 177.93 s | 177.13 s |
| peak sampled RSS | 8.701 GB | 8.699 GB |
| dtype | complex128 | complex128 |
| norm | 0.9999999999995662 | 0.9999999999995662 |

**Decision:** chunk=1 retained as default. **Record:** `records/v0.7b_execution_gate.md`.

## Decision and closure

**Decision dated 2026-12-26: verification closed (v0.7c). P1 full run deferred.**

- v0.7c scientific verification is at commit `f633046` (Gate 6–7 PASS recorded). The closure record was created at `8d232b5`. The published `records/v0.7c_freeze.md` references `5ed6dbd` (following `921acb1`); that later reference is a repository/CI commit, not the scientific verification commit. The Zenodo-described commit is `921acb1`.
- No further changes are authorized on `v0.7c`.
- The original v0.7 (`2f021ea`) and execution branch v0.7b (`7b88d79`) remain unchanged.
- **P1 full run: DEFERRED — NOT STARTED.**

A future full-run decision requires a separate execution plan covering checkpoint and restart integrity, runtime and memory feasibility, recovery after interrupted sessions, verification of uninterrupted versus resumed execution, and explicit authorization before production execution. Any checkpoint implementation or full-run infrastructure must be developed on a new branch, not retrofitted into v0.7c.

> **Verification closure is not production-run completion.**

## Scope

**In scope**

- Helium, fixed nucleus (Z=2).
- Dirac lattice walk.
- Six orderings (P1–P3, N1–N3).
- 28 qubits (24 position + 4 spinor).

**Out of scope**

- Multi-qubit systems, moving nuclei, lithium, beryllium, molecules.
- Noise, error correction, fault tolerance.
- Hardware implementation.
- Chemical accuracy.

## What is measured vs. what is claimed

**Measured (v0.7c):**
- Numerical agreement between independent oracle (chunk=2) and v0.7b (chunk=1) for 7 N=16 operations and the N=16 P1 Strang step, on seeds 600/700 — max_abs=0.0, rel_l2=0.0.
- N=16 one-step execution feasibility (v0.7b, chunk=1) — 177.93s, peak RSS 8.70 GB, complex128.

**Not claimed:**
- Full 2000-step P1 run.
- Equivalence of all six orderings at N=16.
- Long-run stability or convergence.
- Any physical or scientific conclusion from a full production run.
- Equivalence for all possible states/seeds.

---

## Figures

Ten figures from the design paper (`docs/figures/`). The figure set is unchanged from v0.1.

### Figure 01: Scope

<p align="center">
  <img src="docs/figures/Figure_01_Scope.png" alt="Figure 01: Scope" width="900">
</p>

> **Figure 01.** Scope of the design paper: single-particle theorem (Kerstan–Hegemann) vs. the interacting extension (this work).

### Figure 02: Hamiltonian roles

<p align="center">
  <img src="docs/figures/Figure_02_HamiltonianRoles.png" alt="Figure 02: Hamiltonian roles" width="900">
</p>

> **Figure 02.** Three terms of the helium Hamiltonian: kinetic, nuclear attraction, electron–electron repulsion.

### Figure 03: Orderings

<p align="center">
  <img src="docs/figures/Figure_03_Orderings.png" alt="Figure 03: Orderings" width="900">
</p>

> **Figure 03.** Six orderings of one walk step — three palindromes (P1–P3), three non-palindromes (N1–N3).

### Figure 04: Outcomes

<p align="center">
  <img src="docs/figures/Figure_04_Outcomes.png" alt="Figure 04: Outcomes" width="900">
</p>

> **Figure 04.** Four possible outcomes: A (necessity falsified), B (sufficiency falsified), C (both), D (H₁ survives).

### Figure 05: Dispersion schematic

<p align="center">
  <img src="docs/figures/Figure_05_DispersionSchematic.png" alt="Figure 05: Dispersion schematic" width="900">
</p>

> **Figure 05.** S1 — mass gap at k=0, with and without m.

### Figure 06: Box check

<p align="center">
  <img src="docs/figures/Figure_06_BoxCheck.png" alt="Figure 06: Box check" width="900">
</p>

> **Figure 06.** Box-confinement check: density at the boundary vs. peak.

### Figure 07: Protocol flow

<p align="center">
  <img src="docs/figures/Figure_07_ProtocolFlow.png" alt="Figure 07: Protocol flow" width="900">
</p>

> **Figure 07.** Frozen numerical protocol: lattice, ordering, ITP, convergence checks, signature, verdict.

### Figure 08: Combinatorics

<p align="center">
  <img src="docs/figures/Figure_08_Combinatorics.png" alt="Figure 08: Combinatorics" width="900">
</p>

> **Figure 08.** Combinatorics: 630 orderings of the multiset, 6 palindromes, test coverage 3/6 and 3/624.

### Figure 09: Lattice slice

<p align="center">
  <img src="docs/figures/Figure_09_LatticeSlice.png" alt="Figure 09: Lattice slice" width="900">
</p>

> **Figure 09.** Lattice slice: N=16, a=0.25 a.u.

### Figure 10: Memory

<p align="center">
  <img src="docs/figures/Figure_10_Memory.png" alt="Figure 10: Memory" width="900">
</p>

> **Figure 10.** Memory budget: N=16, complex64 vs complex128.

---

## Artifacts

- [Zenodo release (v0.7c.1, version DOI 10.5281/zenodo.25734891)](https://doi.org/10.5281/zenodo.25734891) — latest documentation correction release.
- [Zenodo release (v0.7c, version DOI 10.5281/zenodo.25630199, concept DOI 10.5281/zenodo.25630198)](https://doi.org/10.5281/zenodo.25630199) — v0.7c verification release.
- [Figshare (v0.7c, DOI 10.6084/m9.figshare.35497960)](https://doi.org/10.6084/m9.figshare.35497960) — latest verification record.
- [Records](records/) — `v0.7c_freeze.md`, `v0.7c_publication.md`, `n16_equivalence_gate.md`, `v0.7b_execution_gate.md`, `v0.6_audit.md`, amendments A1/A2.
- [Paper source](paper/v0.1/) — design paper v0.1.
- [Figures](docs/figures/) — 10 figures.
- [Frozen configuration](configs/v0.1.yaml).
- [Frozen seed log](records/seed_log.csv).

**v0.7c is published on Zenodo** (version DOI 10.5281/zenodo.25630199; concept DOI 10.5281/zenodo.25630198) and on Figshare (10.6084/m9.figshare.35497960). See `records/v0.7c_publication.md`.

---

## Repositories

| Platform | URL |
|---|---|
| GitHub | <https://github.com/gitdeeper17/pwd> |
| GitLab | <https://gitlab.com/gitdeeper17/pwd> |
| Gitea | <https://gitea.com/gitdeeper17/pwd> |
| Codeberg | <https://codeberg.org/gitdeeper17/pwd> |
| Bitbucket | <https://bitbucket.org/gitdeeper-17/pwd> |
| PyPI | — |
| Zenodo (v0.7c.1 version DOI) | <https://doi.org/10.5281/zenodo.25734891> |
| Zenodo (v0.7c version DOI) | <https://doi.org/10.5281/zenodo.25630199> |
| Zenodo (concept DOI, all versions) | <https://doi.org/10.5281/zenodo.25630198> |
| Figshare (v0.7c) | <https://doi.org/10.6084/m9.figshare.35497960> |
| OSF Preregistration | <https://doi.org/10.17605/OSF.IO/TRUWS> |
| AsPredicted #334,262 (P1 full run) | <https://aspredicted.org/en49fc.pdf> |
| Website (primary) | <https://gitdeeper17.github.io/pwd/> |
| Website (backup) | <https://pwd-pilot.netlify.app/> |

---

## Related projects

Separate projects — related by author and methodology, not part of pwd.

- **OGP — Operational Geometry Preservation** (Part 1: v1.3-minimal; Part 2: v2.0.0). DOI [10.5281/zenodo.25594479](https://doi.org/10.5281/zenodo.25594479), [10.5281/zenodo.25605167](https://doi.org/10.5281/zenodo.25605167). GitHub: [gitdeeper17/ogp](https://github.com/gitdeeper17/ogp).

### pwd pre-registrations

- **OSF Preregistration** — [10.17605/OSF.IO/TRUWS](https://doi.org/10.17605/OSF.IO/TRUWS)
- **AsPredicted #334,262** (P1 full run) — <https://aspredicted.org/en49fc.pdf>

These projects are distinct. Each has its own README, records, and citations.

---

## Installation and reproduction

**From source**

```bash
git clone https://github.com/gitdeeper17/pwd.git
cd pwd
pip install numpy
pytest -v tests/test_palindromic_helium.py   # expected: 20/20 pass
pytest -v tests/test_convergence.py          # expected: 3/3 + 1 skipped
pytest -v tests/test_chunked_equivalence.py  # expected: 80/80 pass
pytest -v tests/test_oracle_n16.py           # expected: 32/32 pass
```

Full N=16 runs are not authorized (P1 deferred). The verification branch v0.7c is closed.

---

Repository structure

```text
pwd/
├── AUTHORS.md · CHANGELOG.md · CITATION.cff
├── DEPLOY.md · ENVIRONMENT.md · INSTALL.md
├── INVENTORY.md · LICENSE · OSF_REGISTRATION.md
├── PROJECT.md · README.md · SECURITY.md
├── pyproject.toml · requirements.txt
├── .gitignore · .gitlab-ci.yml · .pre-commit-config.yaml
├── configs/
│   └── v0.1.yaml
├── docs/
│   ├── dashboard.html · documentation.html · index.html · reports.html
│   ├── project.json · robots.txt · sitemap.xml
│   └── figures/
│       ├── Figure_01_Scope.png
│       ├── Figure_02_HamiltonianRoles.png
│       ├── Figure_03_Orderings.png
│       ├── Figure_04_Outcomes.png
│       ├── Figure_05_DispersionSchematic.png
│       ├── Figure_06_BoxCheck.png
│       ├── Figure_07_ProtocolFlow.png
│       ├── Figure_08_Combinatorics.png
│       ├── Figure_09_LatticeSlice.png
│       ├── Figure_10_Memory.png
│       └── author.png
├── paper/v0.1/
│   ├── PAPER_v0.1.md
│   ├── PDW_Dirac_Walks_Paper_v0.1.pdf
│   ├── autowidth.py · before.tex · bg.png · bg.py
│   ├── build.sh · fig10.py · figs.py · header.tex
│   └── md/  (s1.md .. s11.md · appendix_a.md · refs.md)
├── records/
│   ├── amendment_A1.md · amendment_A2.md
│   ├── v0.6_audit.md · v0.6_freeze.md
│   ├── v0.7b_execution_gate.md
│   ├── n16_equivalence_gate.md
│   ├── v0.7c_freeze.md
│   ├── v0.7c_publication.md
│   ├── decision.md · paper_review_v0.1.md
│   ├── preregistration.md
│   └── seed_log.csv
├── results/
├── runs/n16/
│   └── .gitkeep
├── src/pwd_walks/
│   ├── __init__.py
│   ├── palindromic_helium.py
│   ├── energy.py · analysis.py · unitary_step.py
│   ├── protocol.py · verdict.py · model.py
│   └── walk.py
├── scripts/
│   ├── run_n16.py
│   ├── generate_figures.py
│   └── patch_*.py · check_*.py  (development scripts, v0.2–v0.6)
└── tests/
    ├── __init__.py
    ├── test_palindromic_helium.py · test_convergence.py
    ├── test_energy_analytic.py · test_analysis_smoke.py
    ├── original_impl.py · test_chunked_equivalence.py
    ├── oracle_n16.py · test_oracle_n16.py
    └── test_oracle_n16_gate67.py
```

---

What this project does not claim

· ✖ That a full 2000-step P1 run has been performed.
· ✖ That all six orderings are equivalent at N=16.
· ✖ That v0.7b is a scientific revision of v0.7 (memory-optimization branch).
· ✖ That v0.7c verification establishes long-run stability or convergence.
· ✖ That the protocol is validated beyond the tested scope.
· ✖ Any physical or scientific conclusion from a full production run.
· ✖ That verification closure is production-run completion.

Limitations

ID Limitation
L1 N=16 equivalence demonstrated only for seeds 600/700.
L2 Full P1 run (2000 steps) not started.
L3 v0.7c verification is one-step; no long-run stability test.
L4 Chunk=1 default; chunk=2/4 not evaluated for full runs.
L5 v0.7c is published on Zenodo (version DOI 10.5281/zenodo.25630199; concept DOI 10.5281/zenodo.25630198). v0.6 is superseded by v0.7c.
L6 No post-hoc threshold changes (A2 revoked; frozen 1e-6 stands).

---

Citation

pwd — latest release (v0.7c.1, Zenodo)

Baladi, S. (2026). Palindromic Dirac Walks (pwd) — v0.7c.1: documentation correction release for v0.7c [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25734891

```bibtex
@software{baladi2026pwd_v0c1,
  author    = {Baladi, Samir},
  title     = {Palindromic Dirac Walks (pwd) — v0.7c.1: documentation correction release for v0.7c},
  year      = {2026},
  version   = {0.7c.1},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25734891},
  url       = {https://doi.org/10.5281/zenodo.25734891}
}
```

pwd — v0.7c release (Zenodo)

Baladi, S. (2026). Palindromic Dirac Walks (pwd) — v0.7c: numerical verification of the palindromic ordering condition for Dirac structure and bound states in helium with electron–electron interaction (Version 0.7c) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25630199

```bibtex
@software{baladi2026pwd,
  author    = {Baladi, Samir},
  title     = {Palindromic Dirac Walks (pwd) — v0.7c: numerical verification of the palindromic ordering condition for Dirac structure and bound states in helium with electron–electron interaction},
  year      = {2026},
  version   = {0.7c},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25630199},
  url       = {https://doi.org/10.5281/zenodo.25630199}
}
```

pwd — verification record (v0.7c, Figshare)

Baladi, S. (2026, December 28). Palindromic Dirac Walks (pwd) — v0.7c: numerical verification of the palindromic ordering condition for Dirac structure and bound states in helium with electron–electron interaction [Computer software]. Figshare. https://doi.org/10.6084/m9.figshare.35497960

pwd — OSF preregistration

Baladi, S. (2026, December 28). Palindromic Dirac Walks (pwd) — v0.7c: numerical verification of the palindromic ordering condition for Dirac structure and bound states in helium with electron–electron interaction. OSF. https://doi.org/10.17605/OSF.IO/TRUWS

pwd — AsPredicted #334,262 (P1 full run)

https://aspredicted.org/en49fc.pdf

---

Author

<p align="center"><img src="https://raw.githubusercontent.com/gitdeeper17/pwd/main/docs/figures/author.png" alt="Samir Baladi" width="480" /></p>

Samir Baladi, author and coordinating editor — Interdisciplinary AI Researcher

Role Interdisciplinary AI Researcher
Affiliation Ronin Institute / Rite of Renaissance
ORCID 0009-0003-8903-0029
GitHub gitdeeper17

---

License

· Documentation and manuscript: CC BY 4.0.
· Code, analysis modules and tests: MIT.

See the repository's LICENSE file for exact terms.

---

<div align="center">

Palindromic Dirac Walks (pwd) · design paper v0.1 · v0.7c verification closed

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance

</div>
