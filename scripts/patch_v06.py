from pathlib import Path
p = Path("src/pwd_walks/palindromic_helium.py")
s = p.read_text()
assert "v0.6" not in s, "v0.6 already applied"

# 1) header
s = s.replace(
    "Palindromic Dirac Walks — Helium test (Draft v0.5, Protocol Section 5)",
    "Palindromic Dirac Walks — Helium test (Draft v0.6, Protocol Section 5)")

# 2) توثيق
s = s.replace(
    "v0.5: potentials use EXACT exponential",
    "v0.6: kinetic/mass block gains RK2 midpoint (_kinetic_block_rk2),\n"
    "    BESIDE the Euler _kinetic_block (kept). Midpoint applied per\n"
    "    operator (X, Y, Z, T), ordering between operators unchanged.\n"
    "    Justification (measured): dt-scaling ratio 1.74 (not 4) after v0.5\n"
    "    proves a remaining O(dt) kinetic Euler component.\n"
    "    v0.5: potentials use EXACT exponential")

# 3) helper — قبل _itp_step_strang
anchor = "    def _itp_step_strang(self, psi, dt, ordering):"
rk2 = '''    def _kinetic_block_rk2(self, psi, dt, ordering):
        """RK2 midpoint per operator. Ordering between operators UNCHANGED."""
        def K_axis(q, d, axis, A):
            g1 = (np.roll(q, -1, axis=2 + axis) - np.roll(q, 1, axis=2 + axis)) / (2 * self.a)
            out = q - d * self._coin_axis(g1, -1j * A, axis_idx=0)
            g2 = (np.roll(out, -1, axis=5 + axis) - np.roll(out, 1, axis=5 + axis)) / (2 * self.a)
            return out - d * self._coin_axis(g2, -1j * A, axis_idx=1)

        def K_T(q, d):
            out = q - d * self._coin_axis(q, BETA * self.mass, axis_idx=0)
            return out - d * self._coin_axis(out, BETA * self.mass, axis_idx=1)

        for op in ordering:
            if op in ("X", "Y", "Z"):
                axis = "XYZ".index(op)
                A = ALPHA[axis]
                mid = K_axis(psi, dt / 2.0, axis, A)
                psi = K_axis(mid, dt, axis, A)
            elif op == "T":
                mid = K_T(psi, dt / 2.0)
                psi = K_T(mid, dt)
            else:
                raise ValueError(op)
        return psi

    def _itp_step_strang_rk2(self, psi, dt, ordering):
        """v0.6: half-V, RK2 kinetic(ordering), half-V."""
        psi = self._apply_potentials(psi, dt / 2.0)
        psi = self._kinetic_block_rk2(psi, dt, ordering)
        psi = self._apply_potentials(psi, dt / 2.0)
        n = np.linalg.norm(psi)
        return psi / n if n > 0 else psi

'''
if anchor not in s:
    print("✘ _itp_step_strang anchor not found")
    raise SystemExit(1)
s = s.replace(anchor, rk2 + anchor, 1)

# 4) run_itp
old = '        step = self._itp_step_strang if method == "strang" else self._itp_step'
new = '''        if method == "strang_rk2":
            step = self._itp_step_strang_rk2
        elif method == "strang":
            step = self._itp_step_strang
        else:
            step = self._itp_step'''
if old in s:
    s = s.replace(old, new, 1)
    print("✔ run_itp: method → strang_rk2")
else:
    print("✘ run_itp anchor not found")
    raise SystemExit(1)

p.write_text(s)
print("v0.6 patched: _kinetic_block_rk2 + _itp_step_strang_rk2")
