"""Deeper dt test: 0.025 vs 0.0125 at FIXED T=10 (N=4, v0.4, Strang, total energy).

Prediction if dt-dominated (Strang O(dt^2)): rel ~ 4.61%/4 ~ 1.1%.
Prediction if a-dominated (central difference O(a^2)): rel ~ 4.6% unchanged.
"""

import time
from pwd_walks.palindromic_helium import HeliumWalk, ORDERINGS


def run(dt, steps):
    w = HeliumWalk(N=4, a=0.5, dt=dt)
    psi, h = w.run_itp(ORDERINGS["P1"], steps=steps, dt=dt, Zeff=2.0, method="strang")
    return w.energy_estimate(psi)


t0 = time.time()

E_a = run(dt=0.025, steps=400)    # T=10
E_b = run(dt=0.0125, steps=800)   # T=10

rel = abs(E_a - E_b) / abs(E_a)
print(f"dt (0.025 vs 0.0125, T=10): E(0.025)={E_a:.6f} vs E(0.0125)={E_b:.6f} rel={rel:.4%}")
print(f"expected if dt-dominated: ~1.15% | if a-dominated: ~4.6%")
print(f"elapsed {time.time()-t0:.0f}s")
