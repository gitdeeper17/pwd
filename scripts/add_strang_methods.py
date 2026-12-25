from pathlib import Path
p = Path("src/pwd_walks/palindromic_helium.py")
s = p.read_text()

if "_itp_step_strang" in s and "def _itp_step_strang" in s:
    print("ℹ _itp_step_strang already exists")
    raise SystemExit(0)

anchor = "    def _itp_step(self, psi, dt, ordering):"
if anchor not in s:
    print("✘ _itp_step anchor not found")
    raise SystemExit(1)

helper = '''    def _apply_potentials(self, psi, dt):
        """One potential factor: psi <- psi - dt*(V_nuc + V_ee)*psi."""
        Vnuc = self._nuc_grid()
        psi = psi - dt * (psi * Vnuc[:, :, :, None, None, None] + psi * Vnuc[None, None, None, :, :, :])
        psi = self._apply_vee(psi, dt)
        return psi

    def _kinetic_block(self, psi, dt, ordering):
        """Kinetic/mass factors IN THE GIVEN ORDER. No potentials."""
        for op in ordering:
            if op in ("X", "Y", "Z"):
                axis = "XYZ".index(op)
                A = ALPHA[axis]
                g1 = (np.roll(psi, -1, axis=2 + axis) - np.roll(psi, 1, axis=2 + axis)) / (2 * self.a)
                psi = psi - dt * self._coin_axis(g1, -1j * A, axis_idx=0)
                g2 = (np.roll(psi, -1, axis=5 + axis) - np.roll(psi, 1, axis=5 + axis)) / (2 * self.a)
                psi = psi - dt * self._coin_axis(g2, -1j * A, axis_idx=1)
            elif op == "T":
                psi = psi - dt * self._coin_axis(psi, BETA * self.mass, axis_idx=0)
                psi = psi - dt * self._coin_axis(psi, BETA * self.mass, axis_idx=1)
            else:
                raise ValueError(op)
        return psi

    def _itp_step_strang(self, psi, dt, ordering):
        """v0.3 Strang: half-V, kinetic(ordering), half-V."""
        psi = self._apply_potentials(psi, dt / 2.0)
        psi = self._kinetic_block(psi, dt, ordering)
        psi = self._apply_potentials(psi, dt / 2.0)
        n = np.linalg.norm(psi)
        return psi / n if n > 0 else psi

'''

s = s.replace(anchor, helper + anchor, 1)
p.write_text(s)
print("✔ _apply_potentials + _kinetic_block + _itp_step_strang added")
