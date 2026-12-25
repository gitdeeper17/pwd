from pathlib import Path
p = Path("tests/test_palindromic_helium.py")
s = p.read_text()

old = '''    w = ph.HeliumWalk(N=4, a=0.5, dt=0.05)
    _, h1 = w.run_itp(ph.ORDERINGS["P1"], steps=100, dt=0.05, method="first")
    _, h2 = w.run_itp(ph.ORDERINGS["P1"], steps=200, dt=0.025, method="first")
    rel_first = abs(h1[-1][1] - h2[-1][1]) / abs(h1[-1][1])
    _, g1 = w.run_itp(ph.ORDERINGS["P1"], steps=100, dt=0.05, method="strang")
    _, g2 = w.run_itp(ph.ORDERINGS["P1"], steps=200, dt=0.025, method="strang")'''

new = '''    w = ph.HeliumWalk(N=4, a=0.5, dt=0.05)
    # T=10 (steps 200 at dt=0.05 vs 400 at dt=0.025) — ensures hist is filled
    _, h1 = w.run_itp(ph.ORDERINGS["P1"], steps=200, dt=0.05, method="first")
    _, h2 = w.run_itp(ph.ORDERINGS["P1"], steps=400, dt=0.025, method="first")
    rel_first = abs(h1[-1][1] - h2[-1][1]) / abs(h1[-1][1])
    _, g1 = w.run_itp(ph.ORDERINGS["P1"], steps=200, dt=0.05, method="strang")
    _, g2 = w.run_itp(ph.ORDERINGS["P1"], steps=400, dt=0.025, method="strang")'''

if old in s:
    s = s.replace(old, new)
    p.write_text(s)
    print("✔ T17 fixed (T=10, steps 200/400)")
else:
    print("✘ T17 anchor not found — send: sed -n '/def test_T17/,/def test_T18/p' tests/test_palindromic_helium.py")
