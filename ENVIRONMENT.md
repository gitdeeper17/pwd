# Environment

**Project:** Palindromic Dirac Walks (pwd)
**Version:** v0.7c

## Python

Python >= 3.10 (tested on 3.13 in Termux, Colab, and workstation).

## Dependencies

- numpy>=1.24 (required)
- pytest>=7.0 (test only)

## Frozen protocol constants (v0.6 / v0.7 / v0.7c)

- Lattice: N=16, a=0.25 a.u., open boundary
- Qubits: 28 (24 position + 4 spinor)
- Tolerance: ε = 0.03
- Reference energy: E_ref = −2.9037 a.u.
- Time step: Δt = 0.05 (primary), 0.025 (fallback)
- Projection: T = 2000 imaginary-time steps
- Singlet projection: mandatory
- Seeds: deterministic

## Special notes

- v0.7c verification: independent oracle (chunk=2) vs v0.7b (chunk=1), N=16, max_abs=0.0, rel_l2=0.0.
- P1 full run: deferred, not started.
- N=16 requires ~30 GB RAM for complex128 (Colab Free 12.36 GB insufficient; workstation/Colab Pro recommended).
