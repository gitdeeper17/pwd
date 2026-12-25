from pathlib import Path
p = Path("src/pwd_walks/palindromic_helium.py")
s = p.read_text()
assert "v0.5" not in s, "v0.5 already applied"

# 1) header
s = s.replace(
    "Palindromic Dirac Walks — Helium test (Draft v0.4, Protocol Section 5)",
    "Palindromic Dirac Walks — Helium test (Draft v0.5, Protocol Section 5)")

# 2) توثيق
s = s.replace(
    "v0.4: energy_estimate()",
    "v0.5: potentials use EXACT exponential exp(-dt*V), not Euler (1-dt*V).\n"
    "    v0.3 Strang structure was symmetric but its factors were first-order\n"
    "    Euler, so overall error stayed O(dt) (diagnosed: dt-error halved,\n"
    "    not quartered, when dt halved: 4.61% -> 2.35%). v0.5 removes the\n"
    "    O(dt) potential error; kinetic Euler O(dt) remains and is tested next.\n"
    "    v0.4: energy_estimate()")

# 3) V_nuc: Euler -> exp
old_nuc = """        Vnuc = self._nuc_grid()
        psi = psi - dt * (psi * Vnuc[:, :, :, None, None, None] + psi * Vnuc[None, None, None, :, :, :])
        psi = self._apply_vee(psi, dt)
        return psi"""
new_nuc = """        Vnuc = self._nuc_grid()
        psi = psi * np.exp(-dt * Vnuc[:, :, :, None, None, None]) * np.exp(-dt * Vnuc[None, None, None, :, :, :])
        psi = self._apply_vee(psi, dt)
        return psi"""
if old_nuc in s:
    s = s.replace(old_nuc, new_nuc)
    print("✔ V_nuc: exp(-dt*V)")
else:
    print("✘ V_nuc anchor not found — أرسل grep")
    raise SystemExit(1)

# 4) V_ee: Euler -> exp
old_vee = "                    psi[:, :, i, j, k, :, :, :] -= dt * V[None, None, :, :, :] * psi[:, :, i, j, k, :, :, :]"
new_vee = "                    psi[:, :, i, j, k, :, :, :] *= np.exp(-dt * V)[None, None, :, :, :]"
if old_vee in s:
    s = s.replace(old_vee, new_vee)
    print("✔ V_ee: exp(-dt*V)")
else:
    print("✘ V_ee anchor not found — أرسل grep")
    raise SystemExit(1)

p.write_text(s)
print("v0.5 patched: exact exp(-dt*V) for V_nuc and V_ee")
