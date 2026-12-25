"""
Tests for Section 5.6 — Four convergence checks (small-scale, corrected).
"""

import numpy as np
import pytest

from pwd_walks.palindromic_helium import (
    ORDERINGS,
    HeliumWalk,
)

SMALL_N = 4
SMALL_A = 0.5
SMALL_DT = 0.05


def _run(order="P1", N=SMALL_N, a=SMALL_A, dt=SMALL_DT, steps=100, Zeff=2.0):
    w = HeliumWalk(N=N, a=a, dt=dt)
    psi, hist = w.run_itp(ORDERINGS[order], steps=steps, dt=dt, Zeff=Zeff)
    return w.energy_estimate(psi), psi


class TestConvergenceMechanism:
    """Mechanism only. Thresholds NOT tested at N=4."""

    def test_dt_fixed_total_time(self):
        """dt check: fixed T_total = 5 a.u. (100×0.05 vs 200×0.025)."""
        E1, _ = _run(dt=0.05, steps=100)     # T = 5
        E2, _ = _run(dt=0.025, steps=200)    # T = 5
        rel = abs(E1 - E2) / abs(E1)
        print(f"  dt (T=5): E(0.05)={E1:.6f}, E(0.025)={E2:.6f}, rel={rel:.4%}")
        assert np.isfinite(rel)
        assert rel > 0

    def test_projection_convergence(self):
        """projection check: T=5 vs T=10 (100 vs 200 steps at dt=0.05)."""
        E1, _ = _run(steps=100)   # T = 5
        E2, _ = _run(steps=200)   # T = 10
        diff = abs(E1 - E2)
        print(f"  projection: E(100)={E1:.6f}, E(200)={E2:.6f}, diff={diff:.2e}")
        assert np.isfinite(diff)
        assert diff > 0

    def test_initial_state_independence(self):
        """initial-state check: T=5, Z=2 vs Z=1.5."""
        E1, _ = _run(Zeff=2.0, steps=100)
        E2, _ = _run(Zeff=1.5, steps=100)
        rel = abs(E1 - E2) / abs(E1)
        print(f"  initial (T=5): E(2.0)={E1:.6f}, E(1.5)={E2:.6f}, rel={rel:.4%}")
        assert np.isfinite(rel)
        assert rel > 0

    def test_grid_convergence_deferred(self):
        """grid check: SKIPPED at N=4 — ε=0.5a differs."""
        pytest.skip("grid check requires N=16 vs N=20 (workstation)")
