"""v0.7 — analysis for Section 6 Tables 2 and 5. Measurement only, no verdict.

S1: gap from unitary_step (potentials off), scaling vs 2m within 3% per m.
S2: energy_total < -4.0 (walk scale) + density decay fit on [1.0, 2.0] a.u.
    vs hydrogenic 0.372 within 3%.
Convergence: restart spread < 0.5%, box-confinement ratio < 1e-6 (FROZEN).
"""
import numpy as np
import energy as E

E_REF = -2.9037
S2_THRESHOLD = -4.0
HYDROGENIC_DECAY = 0.372  # s4.md:133 — l_ref = 1/(2*sqrt(2*I)), I=0.9037
DECAY_WINDOW = (1.0, 2.0)  # s4.md:136 — half-extent 2.0, 2.0/0.372 = 5.4 decay lengths
TOL = 0.03


def s1_gap(ordering, m=1.0):
    """S1: gap at k=0 from unitary_step, potentials off. Returns (gap, rel_err)."""
    from unitary_step import gap_at_zero
    try:
        gap, _ = gap_at_zero(ordering, m=m); gap = float(gap)
    except TypeError:
        gap, _ = gap_at_zero(ordering); gap = float(gap)
    pred = 2.0 * m
    return gap, abs(gap - pred) / pred


def s1_gap_scaling(ordering):
    """S1 scaling across m in {0.5, 1.0, 2.0} per Amendment A2 (partial, active)."""
    results = {}
    for m in (0.5, 1.0, 2.0):
        gap, rel = s1_gap(ordering, m=m)
        results[m] = {
            "gap": gap,
            "predicted": 2.0 * m,
            "rel_err": rel,
            "pass": rel <= TOL,
        }
    all_pass = all(r["pass"] for r in results.values())
    return results, all_pass


def s1_pass(ordering):
    _, passed = s1_gap_scaling(ordering)
    return passed


def density_profile(psi, walk):
    """Radial density: electron-1 density binned by |r|."""
    dens = np.sum(np.abs(psi) ** 2, axis=(0, 1))
    d1 = dens.sum(axis=(3, 4, 5))
    c = walk.c
    X, Y, Z = np.meshgrid(c, c, c, indexing='ij')
    R = np.sqrt(X**2 + Y**2 + Z**2)
    return R, d1


def s2_decay_fit(psi, walk):
    """Fit log(density) vs r on [1.0, 2.0] a.u. Returns (decay, rel_err_vs_0.372)."""
    R, d1 = density_profile(psi, walk)
    mask = (R >= DECAY_WINDOW[0]) & (R <= DECAY_WINDOW[1]) & (d1 > 0)
    r = R[mask]
    y = np.log(d1[mask])
    if len(r) < 2:
        return float("nan"), float("nan")
    slope, _ = np.polyfit(r, y, 1)
    decay = -slope
    return decay, abs(decay - HYDROGENIC_DECAY) / HYDROGENIC_DECAY


def s2_check(psi, walk):
    """S2: energy below threshold + decay within 3%."""
    e_tot = E.energy_total(psi, walk)
    decay, rel = s2_decay_fit(psi, walk)
    return {
        "energy_total": e_tot,
        "below_threshold": bool(e_tot < S2_THRESHOLD),
        "decay": decay,
        "decay_rel_err": rel,
        "decay_within_3pct": bool(rel <= TOL) if not np.isnan(rel) else False,
        "s2_pass": bool((e_tot < S2_THRESHOLD) and (not np.isnan(rel)) and (rel <= TOL)),
    }


def box_confinement_ratio(psi, walk):
    """Boundary density / peak density. Threshold < 1e-6 (s5:38, Table 2)."""
    _, d1 = density_profile(psi, walk)
    b = np.concatenate([
        d1[0, :, :].ravel(), d1[-1, :, :].ravel(),
        d1[:, 0, :].ravel(), d1[:, -1, :].ravel(),
        d1[:, :, 0].ravel(), d1[:, :, -1].ravel(),
    ])
    return float(b.max() / d1.max())


def box_confinement_pass(psi, walk):
    ratio = box_confinement_ratio(psi, walk)
    return ratio, bool(ratio < 1e-6)


def restart_spread(energies):
    """Restart agreement: (max-min)/|mean| over 3 restarts. Threshold < 0.5%."""
    e = np.asarray(energies, dtype=float)
    spread = float((e.max() - e.min()) / abs(e.mean()))
    return spread, bool(spread < 0.005)


def table4_row(ordering, psi, walk):
    """Table 4 row: rest-subtracted energy, relative error vs -2.9037, within 3%."""
    e_comp = E.energy_comparison(psi, walk)
    rel = abs(e_comp - E_REF) / abs(E_REF)
    return {
        "ordering": ordering,
        "palindromic": ordering.startswith("P"),
        "energy_comparison": e_comp,
        "relative_error": rel,
        "within_eps": bool(rel <= TOL),
    }


def signature_row(ordering, psi, walk):
    """Table 5 row: S1 and S2, measured values included."""
    gap, s1_rel = s1_gap(ordering)
    s2 = s2_check(psi, walk)
    return {
        "ordering": ordering,
        "s1_gap": gap,
        "s1_scaling_rel_err": s1_rel,
        "s1_pass": bool((gap > 0) and (s1_rel <= TOL)),
        "s2": s2,
        "s1_and_s2": bool((gap > 0) and (s1_rel <= TOL) and s2["s2_pass"]),
    }
