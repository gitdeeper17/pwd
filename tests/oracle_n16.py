"""Independent memory-bounded oracle for PWD v0.7 equivalence.

Gate 0 (frozen). Once committed, this file must not be modified
without a new record.

Independence conditions:
- Independent constants: ALPHA_O, BETA_O, ORDERINGS_O, E_REF_O, Z_NUC_O
  are re-derived from the v0.7 frozen specification. They are NOT
  imported from palindromic_helium.
- Independent initial_state: literal transcription of the v0.7 formula.
- Independent coin_axis: re-implemented from the v0.7 specification.
- Independent grid and potentials: re-derived.
- No imports from palindromic_helium. No calls to _chunked, _coin_axis,
  _apply_vee, _apply_potentials, _kinetic_block, _itp_step_strang.
- Update order preserved exactly (g1 -> update -> g2 -> update).
- Chunking is a memory optimisation only (chunk=2, different from
  v0.7b's chunk=1). It does NOT change the mathematics.

mass is an explicit parameter (default 1.0).
"""

import numpy as np

# Frozen constants (re-derived from v0.7 specification, not imported)

ALPHA_O = [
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

BETA_O = np.diag([1, 1, -1, -1]).astype(np.complex128)

ORDERINGS_O = {
    "P1": ["X", "Y", "Z", "T", "Z", "Y", "X"],
    "P2": ["Z", "Y", "X", "T", "X", "Y", "Z"],
    "P3": ["X", "Z", "Y", "T", "Y", "Z", "X"],
    "N1": ["Y", "Z", "X", "T", "X", "Y", "Z"],
    "N2": ["Z", "Y", "X", "T", "Z", "Y", "X"],
    "N3": ["T", "X", "Y", "Z", "Z", "Y", "X"],
}

E_REF_O = -2.9037
Z_NUC_O = 2.0


def oracle_c(N, a):
    """1D grid coordinates: (arange(N) - N//2) * a."""
    return (np.arange(N) - N // 2) * a


def oracle_coin_axis(psi, U, axis_idx):
    """Independent spinor-axis operation, re-implemented from v0.7 spec.

    axis_idx == 0: apply U to spinor1 (axis 0)
    axis_idx == 1: apply U to spinor2 (axis 1)
    """
    if axis_idx == 0:
        return np.tensordot(U, psi, axes=([1], [0]))
    elif axis_idx == 1:
        result = np.tensordot(U, psi, axes=([1], [1]))
        return np.moveaxis(result, 0, 1)
    else:
        raise ValueError(f"axis_idx must be 0 or 1, got {axis_idx}")


def oracle_nuc_grid(N, a):
    """Independent V_nuc = -Z_NUC / max(|r|, eps), eps = 0.5*a."""
    C = oracle_c(N, a)
    eps = 0.5 * a
    X, Y, Z = np.meshgrid(C, C, C, indexing="ij")
    R = np.sqrt(X**2 + Y**2 + Z**2 + eps**2)
    return -Z_NUC_O / np.maximum(R, eps)


def oracle_initial_state(N, a, Zeff=2.0):
    """Independent initial_state: literal transcription of v0.7 formula."""
    C = oracle_c(N, a)
    g = np.exp(-Zeff * np.abs(C) / np.sqrt(3.0))
    orb1 = g[:, None, None] * g[None, :, None] * g[None, None, :]
    orb = orb1[:, :, :, None, None, None] * orb1[None, None, None, :, :, :]
    psi = np.zeros((4, 4, N, N, N, N, N, N), dtype=np.complex128)
    psi[0, 1] = orb / np.sqrt(2.0)
    psi[1, 0] = -orb / np.sqrt(2.0)
    psi /= np.linalg.norm(psi)
    return psi


def oracle_apply_vee(psi, N, a, dt, chunk=2):
    """Independent V_ee (softened). Chunked over electron-1 x index.

    Operation order preserved:
      dx, dy, dz -> R = sqrt(dx^2 + dy^2 + dz^2 + eps^2)
      -> V = 1 / max(R, eps) -> psi *= exp(-dt * V).
    """
    C = oracle_c(N, a)
    eps = 0.5 * a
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


def oracle_apply_potentials(psi, N, a, dt, chunk=2):
    """Independent V_nuc (in-place) + V_ee (chunked).

    Order preserved: V_nuc(e1) -> V_nuc(e2) -> V_ee.
    """
    Vnuc = oracle_nuc_grid(N, a)
    psi *= np.exp(-dt * Vnuc[:, :, :, None, None, None])
    psi *= np.exp(-dt * Vnuc[None, None, None, :, :, :])
    return oracle_apply_vee(psi, N, a, dt, chunk=chunk)


def oracle_kinetic_block(psi, N, a, dt, ordering, mass=1.0, chunk=2):
    """Independent kinetic block, chunked with a per-op chunk axis.

    Update order preserved exactly:
      g1 from current chunk_psi -> update chunk_psi ->
      g2 from updated chunk_psi -> update chunk_psi.
    For T: two successive BETA updates on the current chunk_psi.
    mass is an explicit parameter (default 1.0).
    """
    CHUNK_AXIS = {"X": 3, "Y": 4, "Z": 2, "T": 3}
    for op in ordering:
        if op in ("X", "Y", "Z"):
            axis = "XYZ".index(op)
            A = ALPHA_O[axis]
            ca = CHUNK_AXIS[op]
            for j in range(0, N, chunk):
                j_end = min(j + chunk, N)
                sl = [slice(None)] * 8
                sl[ca] = slice(j, j_end)
                chunk_psi = psi[tuple(sl)]
                g1 = (np.roll(chunk_psi, -1, axis=2 + axis)
                      - np.roll(chunk_psi, 1, axis=2 + axis)) / (2 * a)
                chunk_psi -= dt * oracle_coin_axis(g1, -1j * A, axis_idx=0)
                g2 = (np.roll(chunk_psi, -1, axis=5 + axis)
                      - np.roll(chunk_psi, 1, axis=5 + axis)) / (2 * a)
                chunk_psi -= dt * oracle_coin_axis(g2, -1j * A, axis_idx=1)
        elif op == "T":
            ca = CHUNK_AXIS["T"]
            for j in range(0, N, chunk):
                j_end = min(j + chunk, N)
                sl = [slice(None)] * 8
                sl[ca] = slice(j, j_end)
                chunk_psi = psi[tuple(sl)]
                chunk_psi -= dt * oracle_coin_axis(
                    chunk_psi, BETA_O * mass, axis_idx=0
                )
                chunk_psi -= dt * oracle_coin_axis(
                    chunk_psi, BETA_O * mass, axis_idx=1
                )
        else:
            raise ValueError(op)
    return psi


def oracle_itp_step_strang(psi, N, a, dt, ordering, mass=1.0, chunk=2):
    """Independent full Strang step: half-V, kinetic, half-V, normalise."""
    psi = oracle_apply_potentials(psi, N, a, dt / 2.0, chunk=chunk)
    psi = oracle_kinetic_block(psi, N, a, dt, ordering, mass=mass, chunk=chunk)
    psi = oracle_apply_potentials(psi, N, a, dt / 2.0, chunk=chunk)
    n = np.linalg.norm(psi)
    return psi / n if n > 0 else psi
