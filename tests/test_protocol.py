"""Tests for Section 5 — Numerical Protocol (frozen)."""

import pytest
from pwd.protocol import (
    Protocol,
    ConvergenceChecks,
    BoxConfinement,
    SolverRestarts,
)


class TestProtocol:
    def test_N_frozen(self):
        """N = 16 (frozen)."""
        P = Protocol()
        assert P.N == 16

    def test_a_frozen(self):
        """a = 0.25 a.u. (frozen)."""
        P = Protocol()
        assert P.a == 0.25

    def test_tolerance_frozen(self):
        """ε = 0.03 (frozen)."""
        P = Protocol()
        assert P.epsilon == 0.03

    def test_E_ref_frozen(self):
        """E_ref = -2.9037 a.u. (frozen)."""
        P = Protocol()
        assert P.E_ref == pytest.approx(-2.9037)

    def test_dt_frozen(self):
        """Δt = 0.05 a.u. (frozen)."""
        P = Protocol()
        assert P.dt == 0.05

    def test_T_frozen(self):
        """T = 2000 steps (frozen)."""
        P = Protocol()
        assert P.T == 2000

    def test_singlet_required(self):
        """Singlet projection is mandatory."""
        P = Protocol()
        assert P.singlet_projection is True


class TestConvergenceChecks:
    def test_four_checks(self):
        """4 mandatory convergence checks."""
        C = ConvergenceChecks()
        assert len(C.checks) == 4

    def test_dt_threshold(self):
        """Δt check: < 0.5%."""
        C = ConvergenceChecks()
        assert C.dt_threshold == 0.005

    def test_projection_threshold(self):
        """Projection-length check: < 1e-4 a.u."""
        C = ConvergenceChecks()
        assert C.projection_threshold == 1e-4

    def test_initial_state_threshold(self):
        """Initial-state independence: < 0.5%."""
        C = ConvergenceChecks()
        assert C.initial_state_threshold == 0.005

    def test_grid_threshold(self):
        """Grid-resolution check: < 1%."""
        C = ConvergenceChecks()
        assert C.grid_threshold == 0.01


class TestBoxConfinement:
    def test_threshold(self):
        """Boundary/peak density < 1e-6."""
        B = BoxConfinement()
        assert B.threshold == 1e-6

    def test_check_pass(self):
        """Pass when ratio < threshold."""
        B = BoxConfinement()
        assert B.check(ratio=1e-8) is True

    def test_check_fail(self):
        """Fail when ratio > threshold."""
        B = BoxConfinement()
        assert B.check(ratio=1e-4) is False


class TestSolverRestarts:
    def test_three_restarts(self):
        """3 solver restarts."""
        S = SolverRestarts()
        assert S.n_restarts == 3

    def test_spread_threshold(self):
        """Max spread < 0.5%."""
        S = SolverRestarts()
        assert S.spread_threshold == 0.005
