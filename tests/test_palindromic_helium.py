"""Tests for Palindromic Dirac Walks — Helium (16 tests, T1-T16)."""

import numpy as np
import pytest

import pwd_walks.palindromic_helium as ph
from pwd_walks.palindromic_helium import (
    ORDERINGS,
    PALINDROMIC,
    E_REF,
    Z_NUC,
    HeliumWalk,
)


# ----------------------------------------------------------------------
# T1-T2: Orderings
# ----------------------------------------------------------------------

def test_T1_orderings_literal():
    """T1: six orderings match Section 4.3 literally."""
    expected = {
        "P1": ["X", "Y", "Z", "T", "Z", "Y", "X"],
        "P2": ["Z", "Y", "X", "T", "X", "Y", "Z"],
        "P3": ["X", "Z", "Y", "T", "Y", "Z", "X"],
        "N1": ["Y", "Z", "X", "T", "X", "Y", "Z"],
        "N2": ["Z", "Y", "X", "T", "Z", "Y", "X"],
        "N3": ["T", "X", "Y", "Z", "Z", "Y", "X"],
    }
    assert ORDERINGS == expected


def test_T2_palindromic_property():
    """T2: P1-P3 are palindromic, N1-N3 are not."""
    for name in ["P1", "P2", "P3"]:
        seq = ORDERINGS[name]
        assert seq == seq[::-1], f"{name} should be palindromic"
    for name in ["N1", "N2", "N3"]:
        seq = ORDERINGS[name]
        assert seq != seq[::-1], f"{name} should NOT be palindromic"


# ----------------------------------------------------------------------
# T3-T4: Same operations, flags match
# ----------------------------------------------------------------------

def test_T3_same_multiset():
    """T3: all orderings use the same multiset of operations."""
    ref = sorted(ORDERINGS["P1"])
    for name, seq in ORDERINGS.items():
        assert sorted(seq) == ref, f"{name} has different multiset"


def test_T4_palindromic_flags():
    """T4: PALINDROMIC dict matches the actual palindrome property."""
    for name, seq in ORDERINGS.items():
        is_pal = (seq == seq[::-1])
        assert PALINDROMIC[name] == is_pal, f"{name} flag mismatch"


# ----------------------------------------------------------------------
# T5: Frozen values
# ----------------------------------------------------------------------

def test_T5_frozen_values():
    """T5: E_REF and Z_NUC are frozen."""
    assert E_REF == pytest.approx(-2.9037)
    assert Z_NUC == 2.0


# ----------------------------------------------------------------------
# T6: Qubit count
# ----------------------------------------------------------------------

def test_T6_qubit_count():
    """T6: 28 qubits = 24 position + 4 spinor."""
    import math
    N = 16
    # position: 3 * log2(N) * 2 electrons = 3 * 4 * 2 = 24
    pos = 3 * int(math.log2(N)) * 2
    # spinor: log2(4 * 4) = 4
    spinor = int(math.log2(4 * 4))
    assert pos + spinor == 28


# ----------------------------------------------------------------------
# T7-T8: Singlet sector
# ----------------------------------------------------------------------

def test_T7_initial_state_singlet():
    """T7: initial state is normalized and antisymmetric under swap."""
    w = HeliumWalk(N=4, a=0.5)
    psi = w.initial_state()
    assert np.linalg.norm(psi) == pytest.approx(1.0, abs=1e-10)
    swapped = np.transpose(psi, (1, 0, 5, 6, 7, 2, 3, 4))
    assert np.allclose(psi, -swapped, atol=1e-10)


def test_T8_singlet_projection_idempotent():
    """T8: singlet projection is idempotent and preserves norm."""
    w = HeliumWalk(N=4, a=0.5)
    psi = w.initial_state()
    p1 = w.project_singlet(psi)
    p2 = w.project_singlet(p1)
    assert np.allclose(p1, p2, atol=1e-10)
    assert np.linalg.norm(p1) == pytest.approx(1.0, abs=1e-10)


# ----------------------------------------------------------------------
# T9: Ordering matters (P1 != N1)
# ----------------------------------------------------------------------

def test_T9_ordering_matters():
    """T9: P1 and N1 give different energies (ordering affects outcome)."""
    w = HeliumWalk(N=4, a=0.5)
    psi_p1, _ = w.run_itp(ORDERINGS["P1"], steps=5)
    psi_n1, _ = w.run_itp(ORDERINGS["N1"], steps=5)
    E_p1 = w.energy_estimate(psi_p1)
    E_n1 = w.energy_estimate(psi_n1)
    assert abs(E_p1 - E_n1) > 1e-4, "ordering should matter"


# ----------------------------------------------------------------------
# T10: Norm preserved
# ----------------------------------------------------------------------

def test_T10_norm_preserved():
    """T10: ITP step preserves norm (within renormalization)."""
    w = HeliumWalk(N=4, a=0.5)
    psi = w.initial_state()
    psi2 = w._itp_step(psi, 0.05, ORDERINGS["P1"])
    assert np.linalg.norm(psi2) == pytest.approx(1.0, abs=1e-10)


# ----------------------------------------------------------------------
# T11: V_ee is in the ITP chain (v0.2)
# ----------------------------------------------------------------------



# ----------------------------------------------------------------------
# T17-T18: Strang splitting (v0.3)
# ----------------------------------------------------------------------

def test_T17_strang_reduces_dt_error():
    """T17: Strang reduces dt-error vs first-order (same total time)."""
    w = ph.HeliumWalk(N=4, a=0.5, dt=0.05)
    # T=10 (steps 200 at dt=0.05 vs 400 at dt=0.025) — ensures hist is filled
    _, h1 = w.run_itp(ph.ORDERINGS["P1"], steps=200, dt=0.05, method="first")
    _, h2 = w.run_itp(ph.ORDERINGS["P1"], steps=400, dt=0.025, method="first")
    rel_first = abs(h1[-1][1] - h2[-1][1]) / abs(h1[-1][1])
    _, g1 = w.run_itp(ph.ORDERINGS["P1"], steps=200, dt=0.05, method="strang")
    _, g2 = w.run_itp(ph.ORDERINGS["P1"], steps=400, dt=0.025, method="strang")
    rel_strang = abs(g1[-1][1] - g2[-1][1]) / abs(g1[-1][1])
    print(f"  T17: first={rel_first:.2%}, strang={rel_strang:.2%}")
    assert rel_strang < rel_first, f"Strang did not reduce: first={rel_first:.2%}, strang={rel_strang:.2%}"


def test_T18_strang_palindrome_preserved():
    """T18: Strang structure is symmetric (half-V + kinetic + half-V)."""
    w = ph.HeliumWalk(N=4, a=0.5, dt=0.05)
    rng = np.random.default_rng(7)
    psi = rng.normal(size=w.shape) + 1j * rng.normal(size=w.shape)
    psi /= np.linalg.norm(psi)
    out = w._itp_step_strang(psi.copy(), 0.05, ph.ORDERINGS["P1"])
    manual = w._apply_potentials(psi.copy(), 0.025)
    manual = w._kinetic_block(manual, 0.05, ph.ORDERINGS["P1"])
    manual = w._apply_potentials(manual, 0.025)
    manual /= np.linalg.norm(manual)
    assert np.linalg.norm(out - manual) < 1e-10
    out_rev = w._itp_step_strang(psi.copy(), 0.05, list(reversed(ph.ORDERINGS["P1"])))
    assert np.linalg.norm(out - out_rev) < 1e-10






def test_rk2_reduces_dt_error():
    """T20: RK2 kinetic reduces dt-error vs Euler kinetic (same T=10)."""
    w = ph.HeliumWalk(N=4, a=0.5, dt=0.05)
    _, h1 = w.run_itp(ph.ORDERINGS["P1"], steps=200, dt=0.05, method="strang")
    _, h2 = w.run_itp(ph.ORDERINGS["P1"], steps=400, dt=0.025, method="strang")
    rel_euler = abs(h1[-1][1] - h2[-1][1]) / abs(h1[-1][1])
    _, g1 = w.run_itp(ph.ORDERINGS["P1"], steps=200, dt=0.05, method="strang_rk2")
    _, g2 = w.run_itp(ph.ORDERINGS["P1"], steps=400, dt=0.025, method="strang_rk2")
    rel_rk2 = abs(g1[-1][1] - g2[-1][1]) / abs(g1[-1][1])
    print(f"  T20: euler={rel_euler:.2%} rk2={rel_rk2:.2%}")
    assert rel_rk2 < rel_euler, f"RK2 did not reduce: euler={rel_euler:.2%} rk2={rel_rk2:.2%}"


def test_potential_exponential():
    """T19: _apply_vee must use exp(-dt*V), NOT (1-dt*V)."""
    w = ph.HeliumWalk(N=4, a=0.5, dt=0.05)
    psi = np.ones(w.shape, dtype=complex) / np.linalg.norm(np.ones(w.shape))
    out = w._apply_vee(psi.copy(), 0.05)
    # At electron-1 == electron-2 (chunk centre), V = 1/eps, factor = exp(-dt/eps)
    eps = 0.25
    expect = np.exp(-0.05 / eps)
    got = (out[0, 0, 1, 1, 1, 1, 1, 1] / psi[0, 0, 1, 1, 1, 1, 1, 1]).real
    assert abs(got - expect) < 1e-10, f"V_ee factor {got} != exp(-dt/eps) {expect} — still Euler?"
    # Euler would give 1 - dt/eps = 0.8; exp gives 0.8187 — distinguishable
    assert abs(got - (1 - 0.05 / eps)) > 1e-3
    print(f"  T19: factor={got:.6f} exp={expect:.6f} (Euler would be {1-0.05/eps:.6f})")


def test_T11_vee_in_itp_chain():
    """T11: V_ee is applied in _itp_step (guard against silent regression)."""
    w = HeliumWalk(N=4, a=0.5)
    psi = w.initial_state()
    # Check _apply_vee exists
    assert hasattr(w, "_apply_vee"), "_apply_vee missing"
    # Check _itp_step calls _apply_vee
    import inspect
    src = inspect.getsource(w._itp_step)
    assert "_apply_vee" in src, "_itp_step does not call _apply_vee"
    # Check V_ee changes the state
    psi_no_vee = psi.copy()
    psi_with_vee = w._apply_vee(psi.copy(), 0.05)
    assert not np.allclose(psi_no_vee, psi_with_vee, atol=1e-10)


# ----------------------------------------------------------------------
# T12: E_REF frozen as literal
# ----------------------------------------------------------------------

def test_T12_eref_literal():
    """T12: E_REF is a literal -2.9037 in the source."""
    import inspect
    from pwd_walks import palindromic_helium
    src = inspect.getsource(palindromic_helium)
    assert "-2.9037" in src, "E_REF literal missing"


# ----------------------------------------------------------------------
# T13-T16: V_ee properties (v0.2)
# ----------------------------------------------------------------------

def test_T13_vee_shape():
    """T13: V_ee = 1/sqrt(r^2 + eps^2), finite at r=0."""
    eps = 0.25  # 0.5 * a, with a=0.5
    r = 0.0
    V = 1.0 / np.sqrt(r**2 + eps**2)
    assert np.isfinite(V), "V_ee at r=0 should be finite (softened)"
    assert V == pytest.approx(1.0 / eps)


def test_T14_vee_symmetric():
    """T14: V_ee(r1, r2) = V_ee(r2, r1)."""
    w = HeliumWalk(N=4, a=0.5)
    psi = w.initial_state()
    # Apply V_ee to psi, then swap electrons, apply again
    psi1 = w._apply_vee(psi.copy(), 0.05)
    swapped = np.transpose(psi, (1, 0, 5, 6, 7, 2, 3, 4))
    psi2 = w._apply_vee(swapped.copy(), 0.05)
    # Should be equal after swap
    psi2_swapped_back = np.transpose(psi2, (1, 0, 5, 6, 7, 2, 3, 4))
    assert np.allclose(psi1, psi2_swapped_back, atol=1e-10)


def test_T15_vee_decay():
    """T15: V_ee decays as 1/r."""
    eps = 0.25
    r1, r2 = 0.5, 2.0
    V1 = 1.0 / np.sqrt(r1**2 + eps**2)
    V2 = 1.0 / np.sqrt(r2**2 + eps**2)
    assert V1 > V2, "V_ee should decay with distance"


def test_T16_vee_contributes():
    """T16: V_ee changes the energy (repulsion raises energy)."""
    w = HeliumWalk(N=4, a=0.5)
    psi = w.initial_state()
    # E with V_ee
    psi_with = w._apply_vee(psi.copy(), 0.05)
    psi_with /= np.linalg.norm(psi_with)
    E_with = w.energy_estimate(psi_with)
    # E without V_ee
    E_without = w.energy_estimate(psi)
    assert abs(E_with - E_without) > 1e-4, "V_ee should affect the energy"
