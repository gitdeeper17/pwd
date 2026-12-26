"""Smoke: analysis.py runs on a tiny ITP state. Values are NOT protocol results."""
import sys
sys.path.insert(0, "src/pwd_walks")
import numpy as np
from palindromic_helium import HeliumWalk, ORDERINGS
import analysis as A

w = HeliumWalk(N=4, a=0.5, dt=0.05)
psi, _ = w.run_itp(ORDERINGS["P1"], steps=10, dt=0.05, method="strang")
gap, rel = A.s1_gap(ORDERINGS["P1"])
print(f"S1: gap={gap:.6f} rel={rel:.2e} pass={A.s1_pass(ORDERINGS['P1'])}")
s2 = A.s2_check(psi, w)
print(f"S2: E_total={s2['energy_total']:.4f} below={s2['below_threshold']} decay={s2['decay']:.4f} rel={s2['decay_rel_err']:.3f}")
ratio, bpass = A.box_confinement_pass(psi, w)
print(f"Box: ratio={ratio:.2e} pass={bpass} (N=4 smoke will FAIL — expected)")
spread, spass = A.restart_spread([s2['energy_total']] * 3)
print(f"Restart: spread={spread:.2e} pass={spass}")
row = A.table4_row("P1", psi, w)
print(f"Table4: E_comp={row['energy_comparison']:.4f} rel_err={row['relative_error']:.3f}")
print("PASS: analysis.py runs end to end")
