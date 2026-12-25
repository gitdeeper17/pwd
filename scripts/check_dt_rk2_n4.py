"""v0.6 RK2: dt-scaling at FIXED T=10. Ratio should approach 4 if RK2 works."""

import time
from pwd_walks.palindromic_helium import HeliumWalk, ORDERINGS


def run(dt, steps):
    w = HeliumWalk(N=4, a=0.5, dt=dt)
    psi, h = w.run_itp(ORDERINGS["P1"], steps=steps, dt=dt, Zeff=2.0, method="strang_rk2")
    return w.energy_estimate(psi)


t0 = time.time()
E1 = run(0.05, 200)
E2 = run(0.025, 400)
E3 = run(0.0125, 800)
r1 = abs(E1 - E2) / abs(E1)
r2 = abs(E2 - E3) / abs(E2)
print(f"rk2 dt (0.05 vs 0.025): rel={r1:.4%}")
print(f"rk2 dt (0.025 vs 0.0125): rel={r2:.4%}  ratio={r1/r2:.2f} (4 = pure O(dt^2))")
print(f"elapsed {time.time()-t0:.0f}s")
