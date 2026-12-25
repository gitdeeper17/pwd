"""v0.5, N=4: dt 0.05 vs 0.025 at FIXED T=10. DIRECT measurement — no extrapolation."""

import time
from pwd_walks.palindromic_helium import HeliumWalk, ORDERINGS


def run(dt, steps):
    w = HeliumWalk(N=4, a=0.5, dt=dt)
    psi, h = w.run_itp(ORDERINGS["P1"], steps=steps, dt=dt, Zeff=2.0, method="strang")
    return w.energy_estimate(psi)


t0 = time.time()

E_a = run(dt=0.05, steps=200)    # T=10
E_b = run(dt=0.025, steps=400)   # T=10
rel = abs(E_a - E_b) / abs(E_a)
print(f"v0.5 dt (0.05 vs 0.025, T=10): E(0.05)={E_a:.6f} vs E(0.025)={E_b:.6f} rel={rel:.4%}  [gate <0.5%]")
print(f"elapsed {time.time()-t0:.0f}s")
