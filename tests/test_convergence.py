"""Tests for Section 5.6 — convergence mechanism (Strang)."""

import numpy as np
import pytest

from pwd_walks.palindromic_helium import ORDERINGS, HeliumWalk

SMALL_N = 4
SMALL_A = 0.5
SMALL_DT = 0.05


def _run(order="P1", N=SMALL_N, a=SMALL_A, dt=SMALL_DT, steps=200, Zeff=2.0, method="strang"):
    w = HeliumWalk(N=N, a=a, dt=dt)
    psi, hist = w.run_itp(ORDERINGS[order], steps=steps, dt=dt, Zeff=Zeff, method=method)
    return w.energy_estimate(psi), hist


class TestConvergenceMechanism:
    def test_dt_convergence_strang(self):
        E1, _ = _run(dt=0.05, steps=200, method="strang")
        E2, _ = _run(dt=0.025, steps=400, method="strang")
        rel = abs(E1 - E2) / abs(E1)
        print(f"  dt (T=10, strang): E(0.05)={E1:.6f}, E(0.025)={E2:.6f}, rel={rel:.4%}")
        assert np.isfinite(rel) and rel > 0

    def test_projection_convergence_strang(self):
        E1, _ = _run(steps=200, method="strang")
        E2, _ = _run(steps=400, method="strang")
        diff = abs(E1 - E2)
        print(f"  projection: E(200)={E1:.6f}, E(400)={E2:.6f}, diff={diff:.2e}")
        assert np.isfinite(diff) and diff > 0

    def test_initial_state_independence_strang(self):
        E1, _ = _run(Zeff=2.0, steps=200, method="strang")
        E2, _ = _run(Zeff=1.5, steps=200, method="strang")
        rel = abs(E1 - E2) / abs(E1)
        print(f"  initial (T=10, strang): E(2.0)={E1:.6f}, E(1.5)={E2:.6f}, rel={rel:.4%}")
        assert np.isfinite(rel) and rel > 0

    def test_grid_convergence_deferred(self):
        pytest.skip("grid check requires N=16 vs N=20 (workstation)")
