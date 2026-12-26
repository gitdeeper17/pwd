"""Non-circular test: energy_total on a delta state with hand-computed answer.

psi: both electrons at grid centre (origin), spin (0,1).
Expected: E = 2*V_nuc(0) + 1/eps + 0 (kinetic) + 0 (mass).
For N=4, a=0.5: eps=0.25, V_nuc(0) = -2/0.25 = -8, so E = -16 + 4 = -12.
"""
import sys
sys.path.insert(0, "src/pwd_walks")
import numpy as np
from palindromic_helium import HeliumWalk
import energy as E

w = HeliumWalk(N=4, a=0.5, dt=0.05)
psi = np.zeros(w.shape, dtype=complex)
c = w.N // 2
psi[0, 1, c, c, c, c, c, c] = 1.0
eps = 0.5 * w.a
Vnuc0 = w._nuc_grid()[c, c, c]
# BETA = diag(+1,+1,-1,-1): indices 0,1 are BOTH large components (+1).
# psi[0,1] uses only large components -> mass expectation = +m + m = +2,
# NOT m - m. (Beta distinguishes large/small, not spin up/down.)
expected = 2 * Vnuc0 + 1.0 / eps + 2.0 * w.mass
got = E.energy_total(psi, w)
got_method = w.energy_total(psi)
print(f"expected (hand) = {expected:.10f}")
print(f"energy.py       = {got:.10f}")
print(f"method          = {got_method:.10f}")
print(f"diff = {abs(got - expected):.2e}")
assert abs(got - expected) < 1e-10, "energy_total WRONG on delta state"
assert abs(got_method - got) < 1e-12, "method does not delegate to energy.py"
assert abs(E.energy_comparison(psi, w) - (got + 2.0)) < 1e-12
print("PASS: energy_total correct on analytic delta state")
