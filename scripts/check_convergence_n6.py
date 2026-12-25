"""N=5 convergence diagnostic (v0.4, Strang, total energy)."""

import time
from pwd_walks.palindromic_helium import HeliumWalk, ORDERINGS


def run(N=5, a=0.4, dt=0.05, steps=100, Zeff=2.0, method="strang"):
    w = HeliumWalk(N=N, a=a, dt=dt)
    psi, h = w.run_itp(ORDERINGS["P1"], steps=steps, dt=dt, Zeff=Zeff, method=method)
    return w.energy_estimate(psi), w


t0 = time.time()

# 1) dt check: T=5 (100×0.05 vs 200×0.025)
E_a, _ = run(dt=0.05, steps=100)
E_b, _ = run(dt=0.025, steps=200)
print(f"dt (T=5): E(0.05)={E_a:.6f} E(0.025)={E_b:.6f} rel={abs(E_a-E_b)/abs(E_a):.4%}  [gate <0.5%]")

# 2) projection: 100 vs 200 at same dt
E_c, _ = run(dt=0.05, steps=200)
print(f"projection: E(100)={E_a:.6f} E(200)={E_c:.6f} diff={abs(E_a-E_c):.2e}  [gate <1e-4]")

# 3) initial-state: T=5, Z=2 vs Z=1.5
E_d, _ = run(dt=0.05, steps=100, Zeff=1.5)
print(f"initial (T=5): E(2.0)={E_a:.6f} E(1.5)={E_d:.6f} rel={abs(E_a-E_d)/abs(E_a):.4%}  [gate <0.5%]")

print(f"elapsed {time.time()-t0:.0f}s")
