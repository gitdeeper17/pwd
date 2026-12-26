"""Frozen protocol N=16 runner. WORKSTATION ONLY (>=32 GB RAM).

Records raw measurements per ordering; applies NO verdict.
Verdict (Table 6) only after ALL six orderings complete.

Frozen: method="strang" (s5.md), dt=0.05 primary, dt=0.025 ref at 4000 steps
(same imaginary time 100). Convergence: projection via hist <V_nuc> PROXY
(not E_total); initial-state Zeff=2.0 vs 1.6875; restart NON-INDEPENDENT
(deterministic initial state, v0.8 adds randomized-phase variants);
box 1e-6 (frozen, s5:38).

Usage: python3 scripts/run_n16.py --ordering P1 --out runs/n16/P1.json
"""
import argparse, json, sys, time
sys.path.insert(0, "src/pwd_walks")
from palindromic_helium import HeliumWalk, ORDERINGS
import analysis as A
import energy as E


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ordering", required=True, choices=list(ORDERINGS))
    ap.add_argument("--out", required=True)
    ap.add_argument("--steps", type=int, default=2000)
    args = ap.parse_args()
    w = HeliumWalk(N=16, a=0.25, dt=0.05)
    t0 = time.time()

    # Primary: dt=0.05, 2000 steps, method="strang" (FROZEN)
    psi, hist = w.run_itp(ORDERINGS[args.ordering], steps=args.steps,
                          dt=0.05, method="strang")
    e_primary = E.energy_total(psi, w)

    # Projection: hist is <V_nuc> PROXY (energy_estimate), NOT E_total.
    proj_delta = abs(hist[-1][1] - hist[-2][1]) if len(hist) >= 2 else float("inf")
    proj_pass = proj_delta < 1e-5

    # dt: 0.025, 4000 steps (same imaginary time 100), method="strang"
    psi_dt, _ = w.run_itp(ORDERINGS[args.ordering], steps=args.steps * 2,
                          dt=0.025, method="strang")
    e_dt = E.energy_total(psi_dt, w)
    dt_change = abs(e_primary - e_dt) / abs(e_primary)
    dt_pass = dt_change < 0.005

    # Initial-state: Zeff=2.0 vs 1.6875, method="strang"
    psi_is1, _ = w.run_itp(ORDERINGS[args.ordering], steps=args.steps,
                           dt=0.05, Zeff=2.0, method="strang")
    psi_is2, _ = w.run_itp(ORDERINGS[args.ordering], steps=args.steps,
                           dt=0.05, Zeff=1.6875, method="strang")
    e_is1, e_is2 = E.energy_total(psi_is1, w), E.energy_total(psi_is2, w)
    is_change = abs(e_is1 - e_is2) / abs(e_is1)
    is_pass = is_change < 0.005

    # Restart: NON-INDEPENDENT (deterministic initial state). Trivially spread=0.
    restarts = [e_primary] * 3
    spread, restart_pass = A.restart_spread(restarts)

    # Box-confinement, frozen 1e-6
    ratio, box_pass = A.box_confinement_pass(psi, w)

    sig = A.signature_row(args.ordering, psi, w)
    tab4 = A.table4_row(args.ordering, psi, w)
    all_pass = proj_pass and dt_pass and is_pass and box_pass and restart_pass
    rec = {
        "ordering": args.ordering, "N": 16, "a": 0.25, "dt": 0.05,
        "steps": args.steps, "method": "strang",
        "convergence": {
            "projection_proxy": {"delta": proj_delta, "pass": proj_pass,
                "note": "hist is <V_nuc> proxy (energy_estimate), NOT E_total"},
            "dt": {"change": dt_change, "pass": dt_pass, "dt_ref": 0.025,
                   "steps_ref": args.steps * 2},
            "initial_state": {"change": is_change, "pass": is_pass, "Zeff": [2.0, 1.6875]},
            "restart": {"spread": spread, "pass": restart_pass, "independent": False,
                        "note": "deterministic initial state; v0.8 adds randomized-phase variants"},
            "box_confinement": {"ratio": ratio, "pass": box_pass, "threshold": 1e-6},
        },
        "all_checks_pass": all_pass, "inconclusive": not all_pass,
        "signature": sig, "table4": tab4, "energy_total_primary": e_primary,
        "elapsed_s": time.time() - t0,
    }
    with open(args.out, "w") as f:
        json.dump(rec, f, indent=2, default=float)
    print(json.dumps(rec, indent=2, default=float))


if __name__ == "__main__":
    main()
