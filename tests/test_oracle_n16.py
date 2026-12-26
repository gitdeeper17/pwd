"""Independence tests for oracle_n16 vs original_impl (N=4, N=6).

Gates 0-5 (small N). Gate 6 (N=16) is in a separate runner.
"""

import numpy as np
import pytest

from original_impl import (
    ORDERINGS as ORDERINGS_ORIG,
    ALPHA as ALPHA_ORIG,
    BETA as BETA_ORIG,
    E_REF as E_REF_ORIG,
    Z_NUC as Z_NUC_ORIG,
    apply_vee_orig,
    apply_potentials_orig,
    kinetic_block_orig,
    itp_step_strang_orig,
)
import oracle_n16 as O

DT = 0.05
TOL = 1e-12


class _Walk:
    def __init__(self, N, a, mass=1.0):
        self.N = N
        self.a = a
        self.mass = mass
        self.c = O.oracle_c(N, a)


def random_state(N, a, seed=0):
    rng = np.random.default_rng(seed)
    shape = (4, 4, N, N, N, N, N, N)
    psi = (rng.standard_normal(shape)
           + 1j * rng.standard_normal(shape)).astype(np.complex128)
    psi /= np.linalg.norm(psi)
    return psi


def compare_states(ref, cand, label):
    assert ref.shape == cand.shape, f"{label}: shape {ref.shape} != {cand.shape}"
    assert ref.dtype == cand.dtype, f"{label}: dtype {ref.dtype} != {cand.dtype}"
    diff = cand - ref
    max_abs = float(np.max(np.abs(diff)))
    rel_l2 = float(np.linalg.norm(diff.ravel())
                   / max(np.linalg.norm(ref.ravel()), 1e-300))
    print(f"{label}: max_abs={max_abs:.3e}, rel_L2={rel_l2:.3e}")
    assert max_abs < TOL, f"{label}: max_abs={max_abs:.3e}"
    assert rel_l2 < TOL, f"{label}: rel_L2={rel_l2:.3e}"


def test_gate0_constants_match():
    for i in range(3):
        assert np.array_equal(O.ALPHA_O[i], ALPHA_ORIG[i])
    assert np.array_equal(O.BETA_O, BETA_ORIG)
    assert O.ORDERINGS_O == ORDERINGS_ORIG
    assert O.E_REF_O == E_REF_ORIG
    assert O.Z_NUC_O == Z_NUC_ORIG


@pytest.mark.parametrize("N", [4, 6])
def test_gate1_initial_state(N):
    a = 0.5
    psi_oracle = O.oracle_initial_state(N, a)
    C = O.oracle_c(N, a)
    g = np.exp(-2.0 * np.abs(C) / np.sqrt(3.0))
    orb1 = g[:, None, None] * g[None, :, None] * g[None, None, :]
    orb = orb1[:, :, :, None, None, None] * orb1[None, None, None, :, :, :]
    psi_ref = np.zeros_like(psi_oracle)
    psi_ref[0, 1] = orb / np.sqrt(2.0)
    psi_ref[1, 0] = -orb / np.sqrt(2.0)
    psi_ref /= np.linalg.norm(psi_ref)
    compare_states(psi_ref, psi_oracle, f"Gate1 N={N} initial_state")


@pytest.mark.parametrize("N", [4, 6])
def test_gate2_apply_vee(N):
    a = 0.5
    w = _Walk(N, a)
    psi0 = random_state(N, a, seed=100 + N)
    ref = apply_vee_orig(w, psi0.copy(), DT)
    cand = O.oracle_apply_vee(psi0.copy(), N, a, DT, chunk=2)
    compare_states(ref, cand, f"Gate2 N={N} Vee")


@pytest.mark.parametrize("N", [4, 6])
def test_gate2_apply_potentials(N):
    a = 0.5
    w = _Walk(N, a)
    psi0 = random_state(N, a, seed=200 + N)
    ref = apply_potentials_orig(w, psi0.copy(), DT)
    cand = O.oracle_apply_potentials(psi0.copy(), N, a, DT, chunk=2)
    compare_states(ref, cand, f"Gate2 N={N} potentials")


@pytest.mark.parametrize("N", [4, 6])
@pytest.mark.parametrize("op", ["X", "Y", "Z", "T"])
def test_gate3_kinetic_single_op(N, op):
    a = 0.5
    w = _Walk(N, a)
    psi0 = random_state(N, a, seed=300 + N)
    ref = kinetic_block_orig(w, psi0.copy(), DT, [op])
    cand = O.oracle_kinetic_block(psi0.copy(), N, a, DT, [op], chunk=2)
    compare_states(ref, cand, f"Gate3 N={N} [{op}]")


@pytest.mark.parametrize("N", [4, 6])
@pytest.mark.parametrize("ordering_name", ["P1", "P2", "P3", "N1", "N2", "N3"])
def test_gate4_kinetic_ordering(N, ordering_name):
    a = 0.5
    w = _Walk(N, a)
    psi0 = random_state(N, a, seed=400 + N)
    ordering = ORDERINGS_ORIG[ordering_name]
    ref = kinetic_block_orig(w, psi0.copy(), DT, ordering)
    cand = O.oracle_kinetic_block(psi0.copy(), N, a, DT, ordering, chunk=2)
    compare_states(ref, cand, f"Gate4 N={N} {ordering_name}")


@pytest.mark.parametrize("N", [4, 6])
@pytest.mark.parametrize("ordering_name", ["P1", "N3"])
def test_gate5_strang(N, ordering_name):
    a = 0.5
    w = _Walk(N, a)
    psi0 = random_state(N, a, seed=500 + N)
    ordering = ORDERINGS_ORIG[ordering_name]
    ref = itp_step_strang_orig(w, psi0.copy(), DT, ordering)
    cand = O.oracle_itp_step_strang(psi0.copy(), N, a, DT, ordering, chunk=2)
    compare_states(ref, cand, f"Gate5 N={N} {ordering_name}")
    assert abs(np.linalg.norm(ref) - 1.0) < 1e-12
    assert abs(np.linalg.norm(cand) - 1.0) < 1e-12


def test_coin_axis_axis_idx_1_explicit():
    """Explicit swap test for axis_idx=1 — catches axis permutation errors."""
    P = np.array([
        [0, 0, 0, 1],
        [0, 0, 1, 0],
        [0, 1, 0, 0],
        [1, 0, 0, 0],
    ], dtype=np.complex128)
    shape = (4, 4, 2, 2, 2, 2, 2, 2)
    psi = np.arange(np.prod(shape), dtype=np.float64).reshape(shape)
    psi = psi.astype(np.complex128) + 1j * 0
    expected = np.tensordot(P, psi, axes=([1], [1]))
    expected = np.moveaxis(expected, 0, 1)
    got = O.oracle_coin_axis(psi, P, axis_idx=1)
    compare_states(expected, got, "coin_axis axis_idx=1 explicit swap")
