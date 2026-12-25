from pathlib import Path
p = Path("src/pwd_walks/palindromic_helium.py")
s = p.read_text()
assert "_itp_step_strang" not in s, "v0.3 already applied"

s = s.replace(
    "Palindromic Dirac Walks — Helium test (Draft v0.2, Protocol Section 5)",
    "Palindromic Dirac Walks — Helium test (Draft v0.3, Protocol Section 5)")
s = s.replace(
    "Remaining limitation: first-order ITP splitting — covered by the\n"
    "dt-convergence check (Sec 5.6), not by a claim.",
    "v0.3: Strang splitting ADDED as _itp_step_strang(), BESIDE the v0.2\n"
    "first-order _itp_step() (kept for comparison). Strang structure:\n"
    "  psi <- exp(-dt/2 V) . [kinetic/mass in given order] . exp(-dt/2 V) psi\n"
    "V = V_nuc + V_ee. Half-potentials identical for all orderings;\n"
    "ordering varies ONLY in the kinetic block. Palindrome preserved:\n"
    "half-V + kinetic + half-V is symmetric by construction.")

anchor = "    def _itp_step(self, psi, dt, ordering):"
helper = '''    def _apply_potentials(self, psi, dt):
        """One potential factor: psi <- psi - dt*(V_nuc + V_ee)*psi.
        Used by v0.2 (full dt) and v0.3 (half dt, twice)."""
        Vnuc = self._nuc_grid()
        psi = psi - dt * (psi * Vnuc[:, :, :, None, None, None] + psi * Vnuc[None, None, None, :, :, :])
        psi = self._apply_vee(psi, dt)
        return psi

    def _kinetic_block(self, psi, dt, ordering):
        """Kinetic/mass factors IN THE GIVEN ORDER. No potentials here.
        Shared by v0.2 and v0.3, so ordering differences are identical
        in both versions."""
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
        """v0.3 Strang splitting: half-V, kinetic(ordering), half-V.
        Second-order error O(dt^2) instead of O(dt) in v0.2.
        Palindrome preserved: the two half-V factors are identical and
        symmetric around the kinetic block."""
        psi = self._apply_potentials(psi, dt / 2.0)
        psi = self._kinetic_block(psi, dt, ordering)
        psi = self._apply_potentials(psi, dt / 2.0)
        n = np.linalg.norm(psi)
        return psi / n if n > 0 else psi

'''
assert anchor in s
s = s.replace(anchor, helper + anchor)

old_run = """    def run_itp(self, ordering, steps=2000, dt=None, Zeff=2.0):
        dt = self.dt if dt is None else dt
        psi = self.initial_state(Zeff=Zeff)
        hist = []
        for s in range(steps):
            psi = self._itp_step(psi, dt, ordering)"""
new_run = """    def run_itp(self, ordering, steps=2000, dt=None, Zeff=2.0, method="first"):
        dt = self.dt if dt is None else dt
        step = self._itp_step_strang if method == "strang" else self._itp_step
        psi = self.initial_state(Zeff=Zeff)
        hist = []
        for s in range(steps):
            psi = step(psi, dt, ordering)"""
assert old_run in s
s = s.replace(old_run, new_run)
p.write_text(s)
print("v0.3 patched: _itp_step_strang + _kinetic_block + _apply_potentials")
