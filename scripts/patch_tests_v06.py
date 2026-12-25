from pathlib import Path
p = Path("tests/test_palindromic_helium.py")
s = p.read_text()

if "test_rk2_reduces_dt_error" in s:
    print("ℹ T20 already applied")
    raise SystemExit(0)

new_test = '''

def test_rk2_reduces_dt_error():
    """T20: RK2 kinetic reduces dt-error vs Euler kinetic (same T=10)."""
    w = ph.HeliumWalk(N=4, a=0.5, dt=0.05)
    _, h1 = w.run_itp(ph.ORDERINGS["P1"], steps=200, dt=0.05, method="strang")
    _, h2 = w.run_itp(ph.ORDERINGS["P1"], steps=400, dt=0.025, method="strang")
    rel_euler = abs(h1[-1][1] - h2[-1][1]) / abs(h1[-1][1])
    _, g1 = w.run_itp(ph.ORDERINGS["P1"], steps=200, dt=0.05, method="strang_rk2")
    _, g2 = w.run_itp(ph.ORDERINGS["P1"], steps=400, dt=0.025, method="strang_rk2")
    rel_rk2 = abs(g1[-1][1] - g2[-1][1]) / abs(g1[-1][1])
    print(f"  T20: euler={rel_euler:.2%} rk2={rel_rk2:.2%}")
    assert rel_rk2 < rel_euler, f"RK2 did not reduce: euler={rel_euler:.2%} rk2={rel_rk2:.2%}"
'''

marker = "def test_potential_exponential():"
if marker in s:
    s = s.replace(marker, new_test + "\n\n" + marker, 1)
    p.write_text(s)
    print("✔ T20 added")
else:
    print("✘ T19 marker not found")
    raise SystemExit(1)
