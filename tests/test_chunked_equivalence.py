import numpy as np
import pytest

from palindromic_helium import HeliumWalk
from original_impl import (
    ORDERINGS,
    apply_vee_orig,
    apply_potentials_orig,
    kinetic_block_orig,
    itp_step_strang_orig,
)

DT = 0.05
TOL = 1e-12

def random_state(walk, seed=0):
    rng = np.random.default_rng(seed)
    psi = (rng.standard_normal(walk.shape)
           + 1j * rng.standard_normal(walk.shape)).astype(np.complex128)
    psi /= np.linalg.norm(psi)
    return psi

def compare_states(reference, candidate, label):
    assert reference.shape == candidate.shape, \
        f"{label}: shape mismatch: {reference.shape} != {candidate.shape}"
    assert reference.dtype == candidate.dtype, \
        f"{label}: dtype mismatch: {reference.dtype} != {candidate.dtype}"
    diff = candidate - reference
    max_abs = float(np.max(np.abs(diff)))
    rel_l2 = float(np.linalg.norm(diff.ravel())
                   / max(np.linalg.norm(reference.ravel()), 1e-300))
    print(f"{label}: max_abs={max_abs:.3e}, rel_L2={rel_l2:.3e}")
    assert max_abs < TOL, f"{label}: max_abs={max_abs:.3e}"
    assert rel_l2 < TOL, f"{label}: rel_L2={rel_l2:.3e}"

@pytest.mark.parametrize("N", [4, 6])
@pytest.mark.parametrize("chunk", [1, 2, 4])
def test_apply_vee_equivalence(N, chunk):
    walk = HeliumWalk(N=N, a=0.5, dt=DT)
    psi0 = random_state(walk, seed=100 + N)
    reference = apply_vee_orig(walk, psi0.copy(), DT)
    candidate = walk._apply_vee_chunked(psi0.copy(), DT, chunk=chunk)
    compare_states(reference, candidate, f"N={N} _apply_vee chunk={chunk}")

@pytest.mark.parametrize("N", [4, 6])
@pytest.mark.parametrize("chunk", [1, 2, 4])
def test_apply_potentials_equivalence(N, chunk):
    walk = HeliumWalk(N=N, a=0.5, dt=DT)
    psi0 = random_state(walk, seed=200 + N)
    reference = apply_potentials_orig(walk, psi0.copy(), DT)
    candidate = walk._apply_potentials_chunked(psi0.copy(), DT, chunk=chunk)
    compare_states(reference, candidate, f"N={N} _apply_potentials chunk={chunk}")

@pytest.mark.parametrize("N", [4, 6])
@pytest.mark.parametrize("chunk", [1, 2, 4])
@pytest.mark.parametrize("op", ["X", "Y", "Z", "T"])
def test_kinetic_single_operator_equivalence(N, chunk, op):
    walk = HeliumWalk(N=N, a=0.5, dt=DT)
    psi0 = random_state(walk, seed=300 + N)
    reference = kinetic_block_orig(walk, psi0.copy(), DT, [op])
    candidate = walk._kinetic_block_chunked(psi0.copy(), DT, [op], chunk=chunk)
    compare_states(reference, candidate, f"N={N} kinetic [{op}] chunk={chunk}")

@pytest.mark.parametrize("N", [4, 6])
@pytest.mark.parametrize("chunk", [1, 2, 4])
@pytest.mark.parametrize("ordering_name", ["P1", "P2", "P3", "N1", "N2", "N3"])
def test_kinetic_ordering_equivalence(N, chunk, ordering_name):
    walk = HeliumWalk(N=N, a=0.5, dt=DT)
    psi0 = random_state(walk, seed=400 + N)
    ordering = ORDERINGS[ordering_name]
    reference = kinetic_block_orig(walk, psi0.copy(), DT, ordering)
    candidate = walk._kinetic_block_chunked(psi0.copy(), DT, ordering, chunk=chunk)
    compare_states(reference, candidate, f"N={N} kinetic {ordering_name} chunk={chunk}")

@pytest.mark.parametrize("N", [4, 6])
@pytest.mark.parametrize("chunk", [1, 2])
@pytest.mark.parametrize("ordering_name", ["P1", "N3"])
def test_full_strang_step_equivalence(N, chunk, ordering_name):
    walk = HeliumWalk(N=N, a=0.5, dt=DT)
    psi0 = random_state(walk, seed=500 + N)
    ordering = ORDERINGS[ordering_name]
    reference = itp_step_strang_orig(walk, psi0.copy(), DT, ordering)
    candidate = walk._itp_step_strang_chunked(psi0.copy(), DT, ordering, chunk=chunk)
    compare_states(reference, candidate, f"N={N} Strang {ordering_name} chunk={chunk}")
    assert abs(np.linalg.norm(reference) - 1.0) < 1e-12
    assert abs(np.linalg.norm(candidate) - 1.0) < 1e-12
