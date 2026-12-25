from pathlib import Path
p = Path("tests/test_palindromic_helium.py")
s = p.read_text()
assert "test_T17_strang" not in s, "T17/T18 already applied"

# 1) إضافة import ph
old_import = "from pwd_walks.palindromic_helium import ("
new_import = "import pwd_walks.palindromic_helium as ph\nfrom pwd_walks.palindromic_helium import ("
if "import pwd_walks.palindromic_helium as ph" not in s:
    s = s.replace(old_import, new_import, 1)

# 2) T17/T18
new_tests = '''

# ----------------------------------------------------------------------
# T17-T18: Strang splitting (v0.3)
# ----------------------------------------------------------------------

def test_T17_strang_reduces_dt_error():
    """T17: Strang reduces dt-error vs first-order (same total time)."""
    w = ph.HeliumWalk(N=4, a=0.5, dt=0.05)
    _, h1 = w.run_itp(ph.ORDERINGS["P1"], steps=100, dt=0.05, method="first")
    _, h2 = w.run_itp(ph.ORDERINGS["P1"], steps=200, dt=0.025, method="first")
    rel_first = abs(h1[-1][1] - h2[-1][1]) / abs(h1[-1][1])
    _, g1 = w.run_itp(ph.ORDERINGS["P1"], steps=100, dt=0.05, method="strang")
    _, g2 = w.run_itp(ph.ORDERINGS["P1"], steps=200, dt=0.025, method="strang")
    rel_strang = abs(g1[-1][1] - g2[-1][1]) / abs(g1[-1][1])
    print(f"  T17: first={rel_first:.2%}, strang={rel_strang:.2%}")
    assert rel_strang < rel_first, f"Strang did not reduce: first={rel_first:.2%}, strang={rel_strang:.2%}"


def test_T18_strang_palindrome_preserved():
    """T18: Strang structure is symmetric (half-V + kinetic + half-V)."""
    w = ph.HeliumWalk(N=4, a=0.5, dt=0.05)
    rng = np.random.default_rng(7)
    psi = rng.normal(size=w.shape) + 1j * rng.normal(size=w.shape)
    psi /= np.linalg.norm(psi)
    out = w._itp_step_strang(psi.copy(), 0.05, ph.ORDERINGS["P1"])
    manual = w._apply_potentials(psi.copy(), 0.025)
    manual = w._kinetic_block(manual, 0.05, ph.ORDERINGS["P1"])
    manual = w._apply_potentials(manual, 0.025)
    manual /= np.linalg.norm(manual)
    assert np.linalg.norm(out - manual) < 1e-10
    out_rev = w._itp_step_strang(psi.copy(), 0.05, list(reversed(ph.ORDERINGS["P1"])))
    assert np.linalg.norm(out - out_rev) < 1e-10
'''

marker = "def test_T11_vee_in_itp_chain():"
if marker in s:
    s = s.replace(marker, new_tests + "\n\n" + marker, 1)
else:
    s = s.rstrip() + "\n" + new_tests + "\n"

p.write_text(s)
print("T17/T18 added")
