"""v0.7 — total energy for Table 4 (Section 6.3) + S2 threshold (Section 4.4).

Definitions (from the paper, not invented):
  H = sum_electrons(-i alpha.grad + beta*m) + V_nuc + V_ee
  E_total = <psi|H|psi>  (walk scale: includes rest, target -4.9037)
  E_comparison = E_total + 2*m*c^2 = E_total + 2.0  (Table 4 scale, ref -2.9037)
  Relative error (Table 4) = |E_comparison - (-2.9037)| / 2.9037, tol 3%.
  S2 threshold (walk scale): E_total < -4.0.

Kinetic expectation uses the SAME central-difference gradient as the ITP
step, so the energy is the expectation of the Hamiltonian actually evolved.
V_ee expectation is chunked over electron-1 positions (never N^6).
"""
import numpy as np

E_REF = -2.9037
E_TARGET_WALK = -4.9037
E_THRESHOLD_WALK = -4.0
M_REST = 2.0


def energy_potential(psi, walk):
    """<V_nuc> + <V_ee> (diagnostic only, not Table 4)."""
    Vnuc = walk._nuc_grid()
    dens = np.sum(np.abs(psi) ** 2, axis=(0, 1))
    d1 = dens.sum(axis=(3, 4, 5))
    d2 = dens.sum(axis=(0, 1, 2))
    e_nuc = float(np.sum(d1 * Vnuc) + np.sum(d2 * Vnuc))

    N = walk.N
    C = walk.c
    eps = 0.5 * walk.a
    X2, Y2, Z2 = np.meshgrid(C, C, C, indexing='ij')
    e_vee = 0.0
    for i in range(N):
        for j in range(N):
            for k in range(N):
                dx = X2 - C[i]
                dy = Y2 - C[j]
                dz = Z2 - C[k]
                R = np.sqrt(dx**2 + dy**2 + dz**2 + eps**2)
                V = 1.0 / np.maximum(R, eps)
                dens_chunk = np.sum(np.abs(psi[:, :, i, j, k, :, :, :]) ** 2, axis=(0, 1))
                e_vee += float(np.sum(dens_chunk * V))
    return e_nuc + e_vee


def energy_total(psi, walk):
    """<psi|H|psi>, H = sum(-i alpha.grad + beta*m) + V_nuc + V_ee.
    Walk scale: target -4.9037."""
    from palindromic_helium import ALPHA, BETA
    E = 0.0
    for axis in range(3):
        A = ALPHA[axis]
        g1 = (np.roll(psi, -1, axis=2 + axis) - np.roll(psi, 1, axis=2 + axis)) / (2 * walk.a)
        E += np.real(np.sum(np.conj(psi) * walk._coin_axis(g1, -1j * A, axis_idx=0)))
        g2 = (np.roll(psi, -1, axis=5 + axis) - np.roll(psi, 1, axis=5 + axis)) / (2 * walk.a)
        E += np.real(np.sum(np.conj(psi) * walk._coin_axis(g2, -1j * A, axis_idx=1)))
    E += np.real(np.sum(np.conj(psi) * walk._coin_axis(psi, BETA * walk.mass, axis_idx=0)))
    E += np.real(np.sum(np.conj(psi) * walk._coin_axis(psi, BETA * walk.mass, axis_idx=1)))
    E += energy_potential(psi, walk)
    return float(E)


def energy_comparison(psi, walk):
    """Table 4 energy: rest-subtracted. Compare to E_REF = -2.9037."""
    return energy_total(psi, walk) + 2.0 * walk.mass


def relative_error(psi, walk):
    """Table 4 relative error. Within tolerance iff < 0.03."""
    return abs(energy_comparison(psi, walk) - E_REF) / abs(E_REF)


def s2_below_threshold(psi, walk):
    """S2 energy part: E_total < -4.0 in walk scale."""
    return energy_total(psi, walk) < E_THRESHOLD_WALK
