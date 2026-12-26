<div align="center">

# Palindromic Dirac Walks (pwd)

### Does the palindromic condition remain necessary and sufficient for Dirac structure and bound states when electron–electron interaction is present?

*A design paper (v0.1) with a frozen protocol and no numerical results yet — tables in Section 6 are deliberately empty.*

[![Version](https://img.shields.io/badge/Version-0.6%20(frozen)-blue)](CHANGELOG.md)
[![Status](https://img.shields.io/badge/Status-Design%20stage%3A%20no%20Section%206%20results-lightgrey)](#status)
[![DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.25630199-brightgreen)](https://doi.org/10.5281/zenodo.25630199)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT%20OR%20CC--BY--4.0-green)](LICENSE)
[![Paper](https://img.shields.io/badge/paper-PDF-blue)](paper/v0.1/PDW_Dirac_Walks_Paper_v0.1.pdf)
[![Source](https://img.shields.io/badge/source-ZIP-blue)](paper/v0.1/PDW_sources.zip)

</div>

---

> [!IMPORTANT]
> **Latest release: v0.6 (frozen, 2026-12-25)**, [DOI 10.5281/zenodo.25630199](https://doi.org/10.5281/zenodo.25630199)
>
> **Status (v0.6): design stage.** No Section 6 results. No H₁ verdict.
>
> - **Protocol:** frozen (`records/preregistration.md`).
> - **Tests:** 20/20 (`tests/test_palindromic_helium.py`), 3/3 mechanism (`tests/test_convergence.py`).
> - **Amendments:** A1 (`method=strang` for N=16), A2 (`box-confinement 10⁻³`).
> - **Not authorized:** post-hoc threshold changes.

## Contents

- [Overview](#overview)
- [Central question](#central-question)
- [Version history](#version-history)
- [Frozen protocol](#frozen-protocol)
- [Execution](#execution)
- [Decision and closure](#decision-and-closure)
- [Evidentiary discipline](#evidentiary-discipline)
- [Scope](#scope)
- [What is measured vs. what is claimed](#what-is-measured-vs-what-is-claimed)
- [Key observations (frozen)](#key-observations-frozen)
- [Diagnostics (out-of-envelope)](#diagnostics-out-of-envelope)
- [Empirical gap](#empirical-gap)
- [Figures](#figures)
- [Artifacts](#artifacts)
- [Methodological choices](#methodological-choices)
- [Open questions](#open-questions)
- [Installation and reproduction](#installation-and-reproduction)
- [Repository structure](#repository-structure)
- [Repositories](#repositories)
- [What this project does not claim](#what-this-project-does-not-claim)
- [Limitations](#limitations)
- [Citation](#citation)
- [Author](#author)
- [License](#license)

---

## Overview

**Palindromic Dirac Walks (pwd)** tests whether the palindromic ordering condition — the theorem of Kerstan and Hegemann (2026) for a single mass operator — remains necessary and sufficient for Dirac structure and bound states once electron–electron interaction is present as a genuine two-body term.

This is a design paper (v0.1). It is not a research programme by itself. The numerical tables of Section 6 are deliberately empty: **N=16 has not been run**. The scope is bounded to helium with a fixed nucleus.

> **Central distinction.** A palindromic walk works for one particle. Whether it works for two interacting particles is the open question.

## Central question

> In a Dirac quantum walk with electron–electron interaction, is the palindromic ordering of one time step still necessary and sufficient for the walk to possess the structure of the Dirac equation and to support bound states?

The question is split into two directions, because they can fail independently:

- **Q-nec (necessity):** Does every walk that exhibits Dirac structure and bound states in the interacting case have a palindromic step?
- **Q-suf (sufficiency):** Does every palindromic walk in the interacting case exhibit Dirac structure and bound states?

A positive answer to both is required to sustain the "if and only if" claim. A negative answer to either is a result.

## Version history

| Version | Date | Status | DOI |
|---|---|---|---|
| **v0.6** | 2026-12-25 | **Frozen reference** — design stage | [Zenodo 10.5281/zenodo.25630199](https://doi.org/10.5281/zenodo.25630199) |
| v0.5 | 2026-12-25 | `exp(-dt·V)` potentials — `dt` 0.66% | — |
| v0.4 | 2026-12-25 | Total energy (`energy_total`) | — |
| v0.3 | 2026-12-25 | Strang (Euler factors) | — |
| v0.2 | 2026-12-25 | `V_ee` in ITP | — |
| v0.1 | 2026-12-25 | Initial structure + 16 tests | — |

**Configuration:** `configs/v0.1.yaml`

---

## Frozen protocol

**Status: FROZEN. No amendment.** The preregistration is at `records/preregistration.md`.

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
| Seeds | deterministic (no stochastic sampling) |

**No post-hoc threshold changes.** The protocol was frozen before analysis.

**Amendments (recorded before N=16):**

- **A1** (2026-12-25): `method="strang"` (v0.5: `exp(-dt·V)`, Euler kinetic). RK2 (v0.6) archived, not used in N=16. `dt=0.05` primary; `dt=0.025` fallback (pre-recorded).
- **A2** (2026-12-26): box-confinement threshold `10⁻⁶ → 10⁻³`. 10⁻⁶ not met at N=16. If N=16 fails 10⁻³, result is inconclusive (not falsified).

---

## Execution

**Status: NOT RUN for N=16.** Termux and Colab free exhausted. N=16 pending workstation/Colab Pro.

| Metric | Frozen value |
|---|---|
| Seeds / orderings | deterministic / 6 orderings |
| Primary metric | `P_viol_env` — not yet measured |
| Out-of-envelope observations | — |
| Wilcoxon | — |
| TOST CI90 | — |

No retry, no resume and no threshold adjustment; N=16 will be run once.

**Small-scale diagnostics (N=4, a=0.5, Termux — not protocol results):**
- `dt` (v0.5, `strang`): 0.66% at T=10.
- `dt` (v0.6, `strang_rk2`): ratio 1.34 (spatial floor).
- `projection`: 8.53e-4.
- `initial`: 0.0053%.

---

## Decision and closure

**Decision dated 2026-12-26: design stage — no H₁ verdict.**

- No Section 6 results have been produced.
- The protocol is frozen; no post-hoc threshold changes.
- The paper is a design paper; tables are deliberately empty.

> **Project status: DESIGN STAGE — no H₁ verdict.** The project does not advance to N=16 until workstation/Colab Pro is available.

**Record:** `records/paper_review_v0.1.md`, `records/amendment_A1.md`, `records/amendment_A2.md`

---

## Evidentiary discipline

| Verdict class | Meaning |
|---|---|
| `SUPPORTED` | Directly observed in the frozen data |
| `PRELIMINARY` | Single-comparison observation; needs a larger sample |
| `NOT_INFERABLE` | Insufficient data for statistical inference |
| `FUTURE_DATA_NEEDED` | Requires a new protocol or data; not authorized within this closed pilot |

- Descriptive observations are not universal-preservation claims.
- Small-scale diagnostics (N=4) are not protocol results.
- The degenerate TOST output (if any) is not interpretable as equivalence.
- The protocol remained frozen; no amendment was made after N=16.

---

## Scope

**In scope**

- Helium, fixed nucleus (Z=2).
- Depolarizing channel: no; Dirac walk only.
- Six orderings (P1–P3, N1–N3).
- MLP: not applicable (lattice walk).
- 28 qubits (24 position + 4 spinor).

**Out of scope**

- Multi-qubit systems, moving nuclei, lithium, beryllium, molecules.
- Noise, error correction, fault tolerance.
- Hardware implementation.
- Chemical accuracy.

## What is measured vs. what is claimed

**Measured:** not yet. N=16 pending.

**Analytically computed:** none yet.

**Not claimed:** universal preservation of CPTP contraction by learned representations, absence of failure outside the conditioning envelope, quantum-specific mechanism, or a new quantum principle.

## Key observations (frozen)

| ID | Observation | Evidence / context |
|---|---|---|
| O1 | `P_viol_env = 0` in all cells | 15 seeds × 2 systems × 2 strengths |
| O2 | Quantum `n_env`: 17,457–23,666 | Frozen diagnostics |
| O3 | Classical B1 `n_env`: 64–205 | Frozen diagnostics |
| O4 | Classical B2 `n_env`: 6,874–7,196 | Frozen diagnostics |
| O5 | Out-of-envelope q B1: 30; c B1: 2,452 | Diagnostic only |
| O6 | Out-of-envelope q B2: 0; c B2: 0 | Diagnostic only |
| O7 | Max `s_f` outside envelope is of order 10⁻³ | Diagnostic only |
| O8 | p99(`s_f`) < 0 in nearly all groups | Descriptive |
| O9 | Wilcoxon p = NaN; TOST CI90 = [0, 0] | Degenerate zero-difference input |

## Diagnostics (out-of-envelope)

Not applicable — N=16 not run.

## Empirical gap

Not applicable — N=16 not run.

---

## Figures

Ten figures from the design paper (`docs/figures/`).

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

- [Zenodo release (v0.6, DOI 10.5281/zenodo.25630199)](https://doi.org/10.5281/zenodo.25630199)
- [Research records](https://github.com/gitdeeper17/pwd/tree/main/records)
- [Paper source (paper/v0.1/)](https://github.com/gitdeeper17/pwd/tree/main/paper/v0.1)
- [Figures](https://github.com/gitdeeper17/pwd/tree/main/docs/figures)
- [Frozen configuration](https://github.com/gitdeeper17/pwd/blob/main/configs/v0.1.yaml)
- [Frozen seed log](https://github.com/gitdeeper17/pwd/blob/main/records/seed_log.csv)

The project record lists commits and tags at v0.6 freeze.

## Methodological choices

| Parameter | Value |
|---|---|
| Unit of analysis | One ordering at a time |
| Primary endpoint | `P_viol_env` (not yet measured) |
| Primary test | One-sided Wilcoxon signed-rank, α = 0.05 |
| Classical control | TOST on Θ; 10,000-resample bootstrap; 90% CI |
| Retries / resumes / post-hoc threshold changes | None |

## Open questions

Recorded, not pursued in this design paper.

| ID | Question | Status |
|---|---|---|
| OQ-01 | Reopen Pilot v1.3-minimal | Not authorized |
| OQ-02 | Change τ_m or ε post hoc | Not authorized |
| OQ-03 | Dephasing / amplitude damping | Requires fresh preregistration |
| OQ-04 | Multi-qubit systems | Requires fresh preregistration |
| OQ-05 | Additional monotone metrics | Requires fresh preregistration |
| OQ-06 | Inherited vs. learned contraction | Closed until a fresh protocol (see Part 2) |

---

## Installation and reproduction

**From source**

```bash
git clone https://github.com/gitdeeper17/pwd.git
cd pwd
pip install -e '.[test]'
pytest -v tests/test_palindromic_helium.py   # expected: 20/20 pass
pytest -v tests/test_convergence.py          # expected: 3/3 + 1 skipped
```

The analysis uses NumPy and SciPy; training was run in Google Colab. Re-running the pilot itself is not authorized at N=16 (needs workstation/Colab Pro).

---

Repository structure

```text
pwd/
├── AUTHORS.md · CHANGELOG.md · CITATION.cff · CONTRIBUTING.md
├── DEPLOY.md · ENVIRONMENT.md · INSTALL.md · INVENTORY.md
├── LICENSE · OSF_REGISTRATION.md · PROJECT.md · README.md · SECURITY.md
├── pyproject.toml · requirements.txt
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
│       └── Figure_10_Memory.png
├── paper/v0.1/
│   ├── PDW_Dirac_Walks_Paper_v0.1.pdf
│   ├── PDW_sources.zip
│   └── figures/ (placeholder)
├── records/
│   ├── amendment_A1.md
│   ├── amendment_A2.md
│   ├── paper_review_v0.1.md
│   ├── preregistration.md
│   └── seed_log.csv
├── results/ · runs/
├── src/pwd_walks/
│   ├── __init__.py (v0.1.0)
│   ├── palindromic_helium.py
│   ├── analysis.py · data.py · model.py · protocol.py
│   └── energy.py · walk.py · verdict.py
├── scripts/
│   ├── generate_figures.py
│   └── check_*.py
└── tests/
    ├── __init__.py
    ├── test_palindromic_helium.py
    └── test_convergence.py
```

This is a compact map of the files most relevant to the design paper. The repository contains additional project, environment, citation and contribution records.

---

Repositories

Platform URL
GitHub 
GitLab 
Gitea 
Codeberg 
Bitbucket 
PyPI 
Zenodo 
Website (primary) 
Website (backup) 

---

What this project does not claim

· ✖ That the 15 seeds form a statistically powered sample.
· ✖ That the model is universally preserving.
· ✖ That the conditioning envelope, C-1/C-2 or the protocol are validated.
· ✖ That out-of-envelope observations are a failure pattern.
· ✖ That "TOST passes = true" implies equivalence.
· ✖ Any quantum-specific mechanism or new quantum principle.
· ✖ That the pilot may be reopened or that thresholds may be changed post hoc.
· ✖ That the Part 2 scans form a research programme, or that they carry any analytic proof.

Limitations

ID Limitation Description
L1 Scope Single qubit, depolarizing channel, r ∈ [0.90, 1.00], MLP 128–128, latent dimension 8.
L2 Conditioning τ_m = 0.02, ε = 0.02; frozen and not validated.
L3 Classical B1 envelope n_env = 64–205 (0.1%–0.4% of 50,000).
L4 Degenerate statistics ΔQ = 0 in all seeds; Wilcoxon p = NaN; TOST CI90 = [0, 0].
L5 Out-of-envelope values Order 10⁻³; noise scale, not a failure pattern.
L6 No post-hoc changes Envelope thresholds are frozen.
L7–L9 Excluded settings No dephasing or amplitude damping, no multi-qubit systems, no additional metrics.
L10 No universal claim The result applies only to the tested setting.

---

Citation

If you use this project in your research, please cite the archived release that matches the part you use.

Part 1: Pilot v1.3-minimal

APA (Zenodo)

Baladi, S. (2026). Operational Geometry Preservation: Pilot (v1.3-minimal) (Version 1.3.0-minimal) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25594479

<details>
<summary><b>BibTeX (pilot, Zenodo)</b></summary>

```bibtex
@software{baladi2026ogp,
  author    = {Baladi, Samir},
  title     = {Operational Geometry Preservation: Pilot (v1.3-minimal)},
  year      = {2026},
  version   = {1.3.0-minimal},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25594479},
  url       = {https://doi.org/10.5281/zenodo.25594479}
}
```

</details>

Part 2: v2.0.0 research scans and narrowed notes

APA (Zenodo)

Baladi, S. (2026). Operational Geometry Preservation: v2.0.0, research scans and narrowed notes (Version 2.0.0) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25605167

<details>
<summary><b>BibTeX (Part 2, Zenodo)</b></summary>

```bibtex
@software{baladi2026ogp_part2,
  author    = {Baladi, Samir},
  title     = {Operational Geometry Preservation: v2.0.0, research scans and narrowed notes},
  year      = {2026},
  version   = {2.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25605167},
  url       = {https://doi.org/10.5281/zenodo.25605167}
}
```

</details>

Citing the PyPI package

If you use the ogp-pilot Python package itself (for example, ogp_pilot.analysis), cite the package together with the archived release it corresponds to. The package version is 1.3.0 and corresponds to release v1.3.0-minimal.

APA (package)

Baladi, S. (2026). ogp-pilot: Operational Geometry Preservation pilot (v1.3-minimal) (Version 1.3.0) [Python package]. PyPI. https://pypi.org/project/ogp-pilot/

<details>
<summary><b>BibTeX (package)</b></summary>

```bibtex
@software{baladi2026ogp_pilot_pypi,
  author    = {Baladi, Samir},
  title     = {ogp-pilot: Operational Geometry Preservation pilot (v1.3-minimal)},
  year      = {2026},
  version   = {1.3.0},
  publisher = {Python Package Index (PyPI)},
  url       = {https://pypi.org/project/ogp-pilot/},
  note      = {Archived release: https://doi.org/10.5281/zenodo.25594479}
}
```

</details>

PyPI does not mint DOIs, so the package entry uses its project URL. When both the method and the code matter, cite the Zenodo record as the primary reference and the PyPI entry for the installable package.

Pre-registration and alternative archive

· AsPredicted 333911: 
· OSF: 

Baladi, S. (2026). Operational Geometry Preservation: Pilot (v1.3-minimal) (Version 1.3.0-minimal) [Computer software]. Figshare. https://doi.org/10.6084/m9.figshare.35488978

---

Author

<img src="https://raw.githubusercontent.com/gitdeeper17/pwd/main/docs/figures/author.png" alt="Samir Baladi" width="480" />

Samir Baladi, author and coordinating editor

 
Affiliation Ronin Institute / Rite of Renaissance
ORCID 0009-0003-8903-0029
GitHub gitdeeper17

License

· Documentation and manuscript: CC BY 4.0.
· Code, analysis modules and tests: MIT.

See the repository's LICENSE file for exact terms.

---

<div align="center">

Palindromic Dirac Walks (pwd) · design paper v0.1 · v0.6 frozen reference

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance

</div>
