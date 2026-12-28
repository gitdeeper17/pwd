# Installation

**Project:** Palindromic Dirac Walks (pwd)
**Status:** v0.7c — verification closed

This is a research repository. There is no PyPI package for `pwd`.

## From source

```bash
git clone https://github.com/gitdeeper17/pwd.git
cd pwd
pip install numpy
pytest -v tests/test_palindromic_helium.py   # expected: 20/20 pass
pytest -v tests/test_convergence.py          # expected: 3/3 + 1 skipped
pytest -v tests/test_chunked_equivalence.py  # expected: 80/80 pass
pytest -v tests/test_oracle_n16.py           # expected: 32/32 pass
```

Environment

· Python >= 3.10
· numpy>=1.24
· pytest>=7.0 (for tests)

Notes

· Full N=16 runs are not authorized (P1 deferred).
· The verification branch v0.7c is closed.
· The execution branch v0.7b is closed.
· The v0.7 branch is closed (main).
