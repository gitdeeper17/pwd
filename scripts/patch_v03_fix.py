from pathlib import Path
p = Path("src/pwd_walks/palindromic_helium.py")
s = p.read_text()

# إذا كان v0.3 قد طُبّق جزئيًا (helper + header) — نكمل فقط run_itp
if "method='first'" not in s and 'method="first"' not in s:
    # استبدال run_itp
    old = '''    def run_itp(self, ordering, steps=2000, dt=None, Zeff=2.0):
        """Run imaginary-time projection."""
        dt = self.dt if dt is None else dt
        psi = self.initial_state(Zeff=Zeff)
        hist = []
        for s in range(steps):
            psi = self._itp_step(psi, dt, ordering)
            psi = self.project_singlet(psi)
            if (s + 1) % 200 == 0 or steps <= 50:
                hist.append((s + 1, self.energy_estimate(psi)))
        return psi, hist'''

    new = '''    def run_itp(self, ordering, steps=2000, dt=None, Zeff=2.0, method="first"):
        """Run imaginary-time projection. method: 'first' (v0.2) or 'strang' (v0.3)."""
        dt = self.dt if dt is None else dt
        step = self._itp_step_strang if method == "strang" else self._itp_step
        psi = self.initial_state(Zeff=Zeff)
        hist = []
        for s in range(steps):
            psi = step(psi, dt, ordering)
            psi = self.project_singlet(psi)
            if (s + 1) % 200 == 0 or steps <= 50:
                hist.append((s + 1, self.energy_estimate(psi)))
        return psi, hist'''

    if old in s:
        s = s.replace(old, new)
        print("✔ run_itp patched")
    else:
        # fallback — استبدال جزئي
        s = s.replace(
            "def run_itp(self, ordering, steps=2000, dt=None, Zeff=2.0):",
            'def run_itp(self, ordering, steps=2000, dt=None, Zeff=2.0, method="first"):'
        )
        s = s.replace(
            "        for s in range(steps):\n            psi = self._itp_step(psi, dt, ordering)",
            '        step = self._itp_step_strang if method == "strang" else self._itp_step\n        for s in range(steps):\n            psi = step(psi, dt, ordering)'
        )
        print("✔ run_itp patched (fallback)")

    p.write_text(s)
else:
    print("ℹ run_itp already has method param")
