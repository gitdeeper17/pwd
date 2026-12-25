from pathlib import Path
p = Path("tests/test_palindromic_helium.py")
s = p.read_text()

if "test_potential_exponential" in s:
    print("ℹ T19 already applied")
    raise SystemExit(0)

new_test = '''

def test_potential_exponential():
    """T19: _apply_vee must use exp(-dt*V), NOT (1-dt*V)."""
    w = ph.HeliumWalk(N=4, a=0.5, dt=0.05)
    psi = np.ones(w.shape, dtype=complex) / np.linalg.norm(np.ones(w.shape))
    out = w._apply_vee(psi.copy(), 0.05)
    # At electron-1 == electron-2 (chunk centre), V = 1/eps, factor = exp(-dt/eps)
    eps = 0.25
    expect = np.exp(-0.05 / eps)
    got = (out[0, 0, 1, 1, 1, 1, 1, 1] / psi[0, 0, 1, 1, 1, 1, 1, 1]).real
    assert abs(got - expect) < 1e-10, f"V_ee factor {got} != exp(-dt/eps) {expect} — still Euler?"
    # Euler would give 1 - dt/eps = 0.8; exp gives 0.8187 — distinguishable
    assert abs(got - (1 - 0.05 / eps)) > 1e-3
    print(f"  T19: factor={got:.6f} exp={expect:.6f} (Euler would be {1-0.05/eps:.6f})")
'''

# marker: أضف قبل test_T11_vee_in_itp_chain
marker = "def test_T11_vee_in_itp_chain():"
if marker in s:
    s = s.replace(marker, new_test + "\n\n" + marker, 1)
    p.write_text(s)
    print("✔ T19 added (before T11)")
else:
    print("✘ T11 marker not found — send: grep -n 'def test_' tests/test_palindromic_helium.py")
    raise SystemExit(1)
