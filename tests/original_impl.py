"""
Frozen reference implementation from PWD v0.7.
Do not import implementation methods from the production class here.
This file is for equivalence testing only.
"""

import numpy as np

E_REF = -2.9037
Z_NUC = 2.0

ALPHA = [
    np.array([
        [0, 0, 0, 1],
        [0, 0, 1, 0],
        [0, 1, 0, 0],
        [1, 0, 0, 0],
    ], dtype=np.complex128),

    np.array([
        [0, 0, 0, -1j],
        [0, 0, 1j, 0],
        [0, -1j, 0, 0],
        [1j, 0, 0, 0],
    ], dtype=np.complex128),

    np.array([
        [0, 0, 1, 0],
        [0, 0, 0, -1],
        [1, 0, 0, 0],
        [0, -1, 0, 0],
    ], dtype=np.complex128),
]

BETA = np.diag([1, 1, -1, -1]).astype(np.complex128)

ORDERINGS = {
    "P1": ["X", "Y", "Z", "T", "Z", "Y", "X"],
    "P2": ["Z", "Y", "X", "T", "X", "Y", "Z"],
    "P3": ["X", "Z", "Y", "T", "Y", "Z", "X"],
    "N1": ["Y", "Z", "X", "T", "X", "Y", "Z"],
    "N2": ["Z", "Y", "X", "T", "Z", "Y", "X"],
    "N3": ["T", "X", "Y", "Z", "Z", "Y", "X"],
}

def coin_axis_orig(psi, U, axis_idx):
    """Frozen v0.7 spinor-axis operation."""
    if axis_idx == 0:
        return np.tensordot(U, psi, axes=([1], [0]))
    if axis_idx == 1:
        result = np.tensordot(U, psi, axes=([1], [1]))
        return np.moveaxis(result, 0, 1)
    raise ValueError(f"axis_idx must be 0 or 1, got {axis_idx}")

def nuc_grid_orig(walk):
    C = walk.c
    eps = 0.5 * walk.a
    X, Y, Z = np.meshgrid(C, C, C, indexing="ij")
    R = np.sqrt(X**2 + Y**2 + Z**2 + eps**2)
    return -Z_NUC / np.maximum(R, eps)

def apply_vee_orig(walk, psi, dt):
    C = walk.c
    eps = 0.5 * walk.a
    X1, Y1, Z1 = np.meshgrid(C, C, C, indexing="ij")
    dx = X1[..., None, None, None] - X1[None, None, None, ...]
    dy = Y1[..., None, None, None] - Y1[None, None, None, ...]
    dz = Z1[..., None, None, None] - Z1[None, None, None, ...]
    R = np.sqrt(dx**2 + dy**2 + dz**2 + eps**2)
    V = 1.0 / np.maximum(R, eps)
    psi *= np.exp(-dt * V[None, None, :, :, :, :, :, :])
    return psi

def apply_potentials_orig(walk, psi, dt):
    Vnuc = nuc_grid_orig(walk)
    psi = (
        psi
        * np.exp(-dt * Vnuc[:, :, :, None, None, None])
        * np.exp(-dt * Vnuc[None, None, None, :, :, :])
    )
    psi = apply_vee_orig(walk, psi, dt)
    return psi

def kinetic_block_orig(walk, psi, dt, ordering):
    for op in ordering:
        if op in ("X", "Y", "Z"):
            axis = "XYZ".index(op)
            A = ALPHA[axis]
            g1 = (np.roll(psi, -1, axis=2 + axis)
                  - np.roll(psi, 1, axis=2 + axis)) / (2 * walk.a)
            psi = psi - dt * coin_axis_orig(g1, -1j * A, axis_idx=0)
            g2 = (np.roll(psi, -1, axis=5 + axis)
                  - np.roll(psi, 1, axis=5 + axis)) / (2 * walk.a)
            psi = psi - dt * coin_axis_orig(g2, -1j * A, axis_idx=1)
        elif op == "T":
            psi = psi - dt * coin_axis_orig(psi, BETA * walk.mass, axis_idx=0)
            psi = psi - dt * coin_axis_orig(psi, BETA * walk.mass, axis_idx=1)
        else:
            raise ValueError(op)
    return psi

def itp_step_strang_orig(walk, psi, dt, ordering):
    psi = apply_potentials_orig(walk, psi, dt / 2.0)
    psi = kinetic_block_orig(walk, psi, dt, ordering)
    psi = apply_potentials_orig(walk, psi, dt / 2.0)
    n = np.linalg.norm(psi)
    return psi / n if n > 0 else psi
