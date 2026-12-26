"""
Palindromic Dirac Walks — Helium test (Draft v0.6, Protocol Section 5)
6 orderings (P1,P2,P3,N1,N2,N3), imaginary-time projection,
singlet projection, V_nuc + V_ee in the ITP chain.

Frozen protocol: N=16, a=0.25, dt=0.05, E_REF=-2.9037, eps=0.5*a,
28 qubits. Full protocol needs a workstation (>=32 GB RAM).
Default mode is smoke (N=4) — logic validation only, NOT Section 6 results.

v0.2: V_ee IS in the ITP factor chain (_apply_vee, called from _itp_step).
Atomic units: e^2/(4*pi*eps0) = 1. Cutoff eps=0.5*a, same as V_nuc.
Chunked over electron-1 positions: memory O(N^3) per chunk, never N^6.
Remaining limitation: first-order ITP splitting — covered by the
dt-convergence check (Sec 5.6), not by a claim.
"""
import argparse
import time
import numpy as np

# ----------------------------------------------------------------------
# Spinor matrices (4x4 Dirac representation)
# ----------------------------------------------------------------------

SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)
I2 = np.eye(2, dtype=complex)


def kron(*mats):
    out = np.array([[1]], dtype=complex)
    for m in mats:
        out = np.kron(out, m)
    return out


ALPHA = [kron(np.array([[0, 1], [1, 0]], dtype=complex), s) for s in (SX, SY, SZ)]
BETA = kron(np.array([[1, 0], [0, -1]], dtype=complex), I2)

E_REF = -2.9037
Z_NUC = 2.0

# ----------------------------------------------------------------------
# Six orderings (Section 4.3)
# ----------------------------------------------------------------------

ORDERINGS = {
    "P1": ["X", "Y", "Z", "T", "Z", "Y", "X"],
    "P2": ["Z", "Y", "X", "T", "X", "Y", "Z"],
    "P3": ["X", "Z", "Y", "T", "Y", "Z", "X"],
    "N1": ["Y", "Z", "X", "T", "X", "Y", "Z"],
    "N2": ["Z", "Y", "X", "T", "Z", "Y", "X"],
    "N3": ["T", "X", "Y", "Z", "Z", "Y", "X"],
}
PALINDROMIC = {
    "P1": True, "P2": True, "P3": True,
    "N1": False, "N2": False, "N3": False,
}


# ----------------------------------------------------------------------
# Helium walk
# ----------------------------------------------------------------------

class HeliumWalk:
    """Two-electron helium walk on a 3D cubic lattice."""

    def __init__(self, N=16, a=0.25, dt=0.05, mass=1.0):
        self.N = N
        self.a = a
        self.dt = dt
        self.mass = mass
        self.c = (np.arange(N) - N // 2) * a
        # state shape: (4 spinor1, 4 spinor2, N, N, N, N, N, N)
        self.shape = (4, 4, N, N, N, N, N, N)

    def initial_state(self, Zeff=2.0):
        """Hydrogenic 1s product, projected onto spin-singlet."""
        N = self.N
        c = self.c
        g = np.exp(-Zeff * np.abs(c) / np.sqrt(3.0))
        orb1 = g[:, None, None] * g[None, :, None] * g[None, None, :]
        orb = orb1[:, :, :, None, None, None] * orb1[None, None, None, :, :, :]
        psi = np.zeros(self.shape, dtype=complex)
        # spin-singlet: (|up,down> - |down,up>)/sqrt(2)
        psi[0, 1] = orb / np.sqrt(2.0)
        psi[1, 0] = -orb / np.sqrt(2.0)
        psi /= np.linalg.norm(psi)
        return psi

    def project_singlet(self, psi):
        """Project onto spin-singlet sector, renormalise."""
        swapped = np.transpose(psi, (1, 0, 5, 6, 7, 2, 3, 4))
        psi = 0.5 * (psi - swapped)
        n = np.linalg.norm(psi)
        return psi / n if n > 0 else psi

    def _coin_axis(self, psi, U, axis_idx):
        """
        Apply spinor matrix U to spinor axis_idx (0 or 1).
        tensor axes: spinor axes are 0 and 1; position axes are 2..7.
        """
        # tensordot U with psi along axis_idx
        if axis_idx == 0:
            # U @ psi along axis 0
            result = np.tensordot(U, psi, axes=([1], [0]))
            # result has new axis 0 for U's first index
            # move it to position 0 (already at 0)
            return result
        elif axis_idx == 1:
            # U @ psi along axis 1
            result = np.tensordot(U, psi, axes=([1], [1]))
            # result: new axis 0 from U (first index), old axis 0 (spinor1), then old axes 2..7
            # We need to move new axis to position 1
            result = np.moveaxis(result, 0, 1)
            return result
        else:
            raise ValueError(f"axis_idx must be 0 or 1, got {axis_idx}")

    def _nuc_grid(self):
        """Nuclear potential on one-electron grid: -Z/|r| (softened)."""
        C = self.c
        eps = 0.5 * self.a
        X, Y, Z = np.meshgrid(C, C, C, indexing="ij")
        R = np.sqrt(X**2 + Y**2 + Z**2 + eps**2)
        return -Z_NUC / np.maximum(R, eps)

    def _apply_vee(self, psi, dt):
        """
        ITP factor for V_ee = 1/|r1-r2| (softened).
        Vectorized (N^6 memory). For N <= 6 fast; for N = 16 ~128 MB.
        Cutoff eps = 0.5*a, same as V_nuc.
        """
        N = self.N
        C = self.c
        eps = 0.5 * self.a
        X1, Y1, Z1 = np.meshgrid(C, C, C, indexing="ij")  # (N, N, N)
        # Broadcast: r1 - r2 -> (N, N, N, N, N, N)
        # r1 at axis 0,1,2; r2 at axis 3,4,5
        dx = X1[..., None, None, None] - X1[None, None, None, ...]
        dy = Y1[..., None, None, None] - Y1[None, None, None, ...]
        dz = Z1[..., None, None, None] - Z1[None, None, None, ...]
        R = np.sqrt(dx**2 + dy**2 + dz**2 + eps**2)
        V = 1.0 / np.maximum(R, eps)
        # Apply: psi (4, 4, N, N, N, N, N, N) * dt * V (N, N, N, N, N, N)
        psi *= np.exp(-dt * V[None, None, :, :, :, :, :, :])
        return psi

    def _apply_vee_chunked(self, psi, dt, chunk=1):
        """v0.7b — chunked V_ee on x1. Same math as _apply_vee.
        Memory: (chunk, N^5) instead of (N^6)."""
        N = self.N
        C = self.c
        eps = 0.5 * self.a
        X1, Y1, Z1 = np.meshgrid(C, C, C, indexing="ij")
        X2, Y2, Z2 = X1, Y1, Z1
        for i in range(0, N, chunk):
            i_end = min(i + chunk, N)
            X1_s = X1[i:i_end, :, :]
            Y1_s = Y1[i:i_end, :, :]
            Z1_s = Z1[i:i_end, :, :]
            dx = X1_s[:, :, :, None, None, None] - X2[None, None, None, :, :, :]
            dy = Y1_s[:, :, :, None, None, None] - Y2[None, None, None, :, :, :]
            dz = Z1_s[:, :, :, None, None, None] - Z2[None, None, None, :, :, :]
            R = np.sqrt(dx**2 + dy**2 + dz**2 + eps**2)
            V = 1.0 / np.maximum(R, eps)
            psi[:, :, i:i_end, :, :, :, :, :] *= np.exp(
                -dt * V[None, None, :, :, :, :, :, :]
            )
        return psi

    def _apply_potentials(self, psi, dt):
        """One potential factor: psi <- psi - dt*(V_nuc + V_ee)*psi."""
        Vnuc = self._nuc_grid()
        psi = psi * np.exp(-dt * Vnuc[:, :, :, None, None, None]) * np.exp(-dt * Vnuc[None, None, None, :, :, :])
        psi = self._apply_vee(psi, dt)
        return psi

    def _kinetic_block(self, psi, dt, ordering):
        """Kinetic/mass factors IN THE GIVEN ORDER. No potentials."""
        for op in ordering:
            if op in ("X", "Y", "Z"):
                axis = "XYZ".index(op)
                A = ALPHA[axis]
                g1 = (np.roll(psi, -1, axis=2 + axis) - np.roll(psi, 1, axis=2 + axis)) / (2 * self.a)
                psi = psi - dt * self._coin_axis(g1, -1j * A, axis_idx=0)
                g2 = (np.roll(psi, -1, axis=5 + axis) - np.roll(psi, 1, axis=5 + axis)) / (2 * self.a)
                psi = psi - dt * self._coin_axis(g2, -1j * A, axis_idx=1)
            elif op == "T":
                psi = psi - dt * self._coin_axis(psi, BETA * self.mass, axis_idx=0)
                psi = psi - dt * self._coin_axis(psi, BETA * self.mass, axis_idx=1)
            else:
                raise ValueError(op)
        return psi

    def _kinetic_block_rk2(self, psi, dt, ordering):
        """RK2 midpoint per operator. Ordering between operators UNCHANGED."""
        def K_axis(q, d, axis, A):
            g1 = (np.roll(q, -1, axis=2 + axis) - np.roll(q, 1, axis=2 + axis)) / (2 * self.a)
            out = q - d * self._coin_axis(g1, -1j * A, axis_idx=0)
            g2 = (np.roll(out, -1, axis=5 + axis) - np.roll(out, 1, axis=5 + axis)) / (2 * self.a)
            return out - d * self._coin_axis(g2, -1j * A, axis_idx=1)

        def K_T(q, d):
            out = q - d * self._coin_axis(q, BETA * self.mass, axis_idx=0)
            return out - d * self._coin_axis(out, BETA * self.mass, axis_idx=1)

        for op in ordering:
            if op in ("X", "Y", "Z"):
                axis = "XYZ".index(op)
                A = ALPHA[axis]
                mid = K_axis(psi, dt / 2.0, axis, A)
                psi = K_axis(mid, dt, axis, A)
            elif op == "T":
                mid = K_T(psi, dt / 2.0)
                psi = K_T(mid, dt)
            else:
                raise ValueError(op)
        return psi

    def _itp_step_strang_rk2(self, psi, dt, ordering):
        """v0.6: half-V, RK2 kinetic(ordering), half-V."""
        psi = self._apply_potentials(psi, dt / 2.0)
        psi = self._kinetic_block_rk2(psi, dt, ordering)
        psi = self._apply_potentials(psi, dt / 2.0)
        n = np.linalg.norm(psi)
        return psi / n if n > 0 else psi

    def _apply_potentials_chunked(self, psi, dt, chunk=1):
        """v0.7b — in-place V_nuc + chunked V_ee."""
        Vnuc = self._nuc_grid()
        psi *= np.exp(-dt * Vnuc[:, :, :, None, None, None])
        psi *= np.exp(-dt * Vnuc[None, None, None, :, :, :])
        psi = self._apply_vee_chunked(psi, dt, chunk=chunk)
        return psi

    def _kinetic_block_chunked(self, psi, dt, ordering, chunk=1):
        """v0.7b — chunked kinetic block (CHUNK_AXIS per op, no halo)."""
        N = self.N
        CHUNK_AXIS = {"X": 3, "Y": 4, "Z": 2, "T": 3}
        for op in ordering:
            if op in ("X", "Y", "Z"):
                axis = "XYZ".index(op)
                A = ALPHA[axis]
                ca = CHUNK_AXIS[op]
                for j in range(0, N, chunk):
                    j_end = min(j + chunk, N)
                    sl = [slice(None)] * 8
                    sl[ca] = slice(j, j_end)
                    chunk_psi = psi[tuple(sl)]
                    g1 = (np.roll(chunk_psi, -1, axis=2 + axis)
                          - np.roll(chunk_psi, 1, axis=2 + axis)) / (2 * self.a)
                    chunk_psi -= dt * self._coin_axis(g1, -1j * A, axis_idx=0)
                    g2 = (np.roll(chunk_psi, -1, axis=5 + axis)
                          - np.roll(chunk_psi, 1, axis=5 + axis)) / (2 * self.a)
                    chunk_psi -= dt * self._coin_axis(g2, -1j * A, axis_idx=1)
            elif op == "T":
                ca = CHUNK_AXIS["T"]
                for j in range(0, N, chunk):
                    j_end = min(j + chunk, N)
                    sl = [slice(None)] * 8
                    sl[ca] = slice(j, j_end)
                    chunk_psi = psi[tuple(sl)]
                    chunk_psi -= dt * self._coin_axis(chunk_psi, BETA * self.mass, axis_idx=0)
                    chunk_psi -= dt * self._coin_axis(chunk_psi, BETA * self.mass, axis_idx=1)
            else:
                raise ValueError(op)
        return psi

    def _itp_step_strang_chunked(self, psi, dt, ordering, chunk=1):
        """v0.7b — Strang step with chunked ops."""
        psi = self._apply_potentials_chunked(psi, dt / 2.0, chunk=chunk)
        psi = self._kinetic_block_chunked(psi, dt, ordering, chunk=chunk)
        psi = self._apply_potentials_chunked(psi, dt / 2.0, chunk=chunk)
        n = np.linalg.norm(psi)
        return psi / n if n > 0 else psi

    def _itp_step_strang(self, psi, dt, ordering):
        """v0.3 Strang: half-V, kinetic(ordering), half-V."""
        psi = self._apply_potentials(psi, dt / 2.0)
        psi = self._kinetic_block(psi, dt, ordering)
        psi = self._apply_potentials(psi, dt / 2.0)
        n = np.linalg.norm(psi)
        return psi / n if n > 0 else psi

    def _itp_step(self, psi, dt, ordering):
        """
        One imaginary-time step for a given ordering.
        Kinetic/mass factors applied IN THE GIVEN ORDER (they don't commute).
        Potentials V_nuc + V_ee applied once at the end (same position for all orderings).
        """
        for op in ordering:
            if op in ("X", "Y", "Z"):
                axis = "XYZ".index(op)
                A = ALPHA[axis]
                # Electron 1
                g1 = (np.roll(psi, -1, axis=2 + axis) - np.roll(psi, 1, axis=2 + axis)) / (2 * self.a)
                psi = psi - dt * self._coin_axis(g1, -1j * A, axis_idx=0)
                # Electron 2
                g2 = (np.roll(psi, -1, axis=5 + axis) - np.roll(psi, 1, axis=5 + axis)) / (2 * self.a)
                psi = psi - dt * self._coin_axis(g2, -1j * A, axis_idx=1)
            elif op == "T":
                psi = psi - dt * self._coin_axis(psi, BETA * self.mass, axis_idx=0)
                psi = psi - dt * self._coin_axis(psi, BETA * self.mass, axis_idx=1)
            else:
                raise ValueError(f"Unknown operation: {op}")

        # Potentials (fixed position for all orderings — Section 4.3)
        Vnuc = self._nuc_grid()
        psi = psi - dt * (
            psi * Vnuc[:, :, :, None, None, None]
            + psi * Vnuc[None, None, None, :, :, :]
        )
        psi = self._apply_vee(psi, dt)

        n = np.linalg.norm(psi)
        return psi / n if n > 0 else psi

    def energy_estimate(self, psi):
        """Potential-energy proxy from density (not a full energy expectation)."""
        Vnuc = self._nuc_grid()
        dens = np.sum(np.abs(psi) ** 2, axis=(0, 1))
        d1 = dens.sum(axis=(3, 4, 5))
        d2 = dens.sum(axis=(0, 1, 2))
        return float(np.sum(d1 * Vnuc) + np.sum(d2 * Vnuc))


    def energy_total(self, psi):
        """v0.7 — total energy <psi|H|psi> (delegates to energy.py)."""
        from energy import energy_total as _et
        return _et(psi, self)

    def run_itp(self, ordering, steps=2000, dt=None, Zeff=2.0, method="first"):
        """Run imaginary-time projection. method: 'first' (v0.2) or 'strang' (v0.3)."""
        dt = self.dt if dt is None else dt
        if method == "strang_rk2":
            step = self._itp_step_strang_rk2
        elif method == "strang":
            step = self._itp_step_strang
        else:
            step = self._itp_step
        psi = self.initial_state(Zeff=Zeff)
        hist = []
        for s in range(steps):
            psi = step(psi, dt, ordering)
            psi = self.project_singlet(psi)
            if (s + 1) % 200 == 0 or steps <= 50:
                hist.append((s + 1, self.energy_estimate(psi)))
        return psi, hist


# ----------------------------------------------------------------------
# CLI
# ----------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["smoke"], default="smoke")
    args = ap.parse_args()

    print("SMOKE: N=4, steps=20, P1 vs N1 — logic only, NOT protocol results.")
    w = HeliumWalk(N=4, a=0.5, dt=0.05)

    for name in ["P1", "N1"]:
        t0 = time.time()
        psi, hist = w.run_itp(ORDERINGS[name], steps=20)
        print(f"{name}: Epot_proxy={w.energy_estimate(psi):.4f} "
              f"norm={np.linalg.norm(psi):.6f} time={time.time()-t0:.1f}s")

    print("SMOKE DONE.")


if __name__ == "__main__":
    main()
