"""v0.7 — unitary single-electron step U(Pi) for S1 (Section 4.4, Amendment A3).

Construction: product of unitary factors in ordering order.
Kinetic: U_j = cos(theta) I - i sin(theta) alpha_j, theta = dt*sin(k_j*a)/a.
Mass:   U_T = cos(dt*m) I - i sin(dt*m) beta.
"""
import numpy as np
from palindromic_helium import ALPHA, BETA, ORDERINGS


def unitary_step(k, ordering, m=1.0, dt=0.05, a=0.25):
    U = np.eye(4, dtype=complex)
    for op in ordering:
        if op in ("X", "Y", "Z"):
            axis = "XYZ".index(op)
            theta = dt * np.sin(k[axis] * a) / a
            F = np.cos(theta) * np.eye(4, dtype=complex) - 1j * np.sin(theta) * ALPHA[axis]
        elif op == "T":
            theta = dt * m
            F = np.cos(theta) * np.eye(4, dtype=complex) - 1j * np.sin(theta) * BETA
        else:
            raise ValueError(op)
        U = F @ U
    return U


def gap_at_zero(ordering, m=1.0, dt=0.05, a=0.25):
    U = unitary_step((0.0, 0.0, 0.0), ordering, m=m, dt=dt, a=a)
    phases = np.angle(np.linalg.eigvals(U))
    E = phases / dt
    pos = E[E > 0]
    neg = E[E < 0]
    return float(np.min(pos) - np.max(neg)), E


if __name__ == "__main__":
    for name, ordering in ORDERINGS.items():
        for m in (0.5, 1.0, 2.0):
            gap, _ = gap_at_zero(ordering, m=m)
            print(f"{name} m={m}: gap={gap:.6f} predicted={2*m:.1f} rel={abs(gap-2*m)/(2*m):.2%}")
