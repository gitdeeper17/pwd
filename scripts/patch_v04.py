from pathlib import Path
p = Path("src/pwd_walks/palindromic_helium.py")
s = p.read_text()
assert "def energy_total" not in s, "v0.4 already applied"

s = s.replace(
    "Palindromic Dirac Walks — Helium test (Draft v0.3, Protocol Section 5)",
    "Palindromic Dirac Walks — Helium test (Draft v0.4, Protocol Section 5)")
s = s.replace(
    "Palindrome preserved:",
    "v0.4: energy_estimate() now returns TOTAL energy (kinetic + mass +\n"
    "    V_nuc + V_ee). The old potential-only value moves to energy_potential()\n"
    "    (diagnostic only). Convergence checks must use total energy.\n"
    "    Palindrome preserved:")

old = '''    def energy_estimate(self, psi):
        Vnuc = self._nuc_grid()
        dens = np.sum(np.abs(psi)**2, axis=(0, 1))
        d1 = dens.sum(axis=(3, 4, 5))
        d2 = dens.sum(axis=(0, 1, 2))
        return float(np.sum(d1 * Vnuc) + np.sum(d2 * Vnuc))
'''

new = '''    def energy_potential(self, psi):
        """Potential-only energy (v0.2 diagnostic). NOT for convergence checks."""
        Vnuc = self._nuc_grid()
        dens = np.sum(np.abs(psi)**2, axis=(0, 1))
        d1 = dens.sum(axis=(3, 4, 5))
        d2 = dens.sum(axis=(0, 1, 2))
        e_nuc = float(np.sum(d1 * Vnuc) + np.sum(d2 * Vnuc))
        N = self.N
        C = self.c
        eps = 0.5 * self.a
        X2, Y2, Z2 = np.meshgrid(C, C, C, indexing='ij')
        e_vee = 0.0
        for i in range(N):
            for j in range(N):
                for k in range(N):
                    dx = X2 - C[i]
                    dy = Y2 - C[j]
                    dz = Z2 - C[k]
                    R = np.sqrt(dx**2 + dy**2 + dz**2 + eps**2)
                    V = 1.0 / np.maximum(R, eps)
                    dens_chunk = np.sum(np.abs(psi[:, :, i, j, k, :, :, :])**2, axis=(0, 1))
                    e_vee += float(np.sum(dens_chunk * V))
        return e_nuc + e_vee

    def energy_total(self, psi):
        """Total energy <psi|H|psi>. H = -i alpha.grad + beta*m + V_nuc + V_ee."""
        E = 0.0
        for axis in range(3):
            A = ALPHA[axis]
            g1 = (np.roll(psi, -1, axis=2 + axis) - np.roll(psi, 1, axis=2 + axis)) / (2 * self.a)
            E += np.real(np.sum(np.conj(psi) * self._coin_axis(g1, -1j * A, axis_idx=0)))
            g2 = (np.roll(psi, -1, axis=5 + axis) - np.roll(psi, 1, axis=5 + axis)) / (2 * self.a)
            E += np.real(np.sum(np.conj(psi) * self._coin_axis(g2, -1j * A, axis_idx=1)))
        E += np.real(np.sum(np.conj(psi) * self._coin_axis(psi, BETA * self.mass, axis_idx=0)))
        E += np.real(np.sum(np.conj(psi) * self._coin_axis(psi, BETA * self.mass, axis_idx=1)))
        E += self.energy_potential(psi)
        return float(E)

    def energy_estimate(self, psi):
        """v0.4: TOTAL energy. Old potential-only value is energy_potential()."""
        return self.energy_total(psi)
'''

if old in s:
    s = s.replace(old, new)
    p.write_text(s)
    print("v0.4 patched: energy_estimate() = total energy")
else:
    print("✘ energy_estimate anchor not found")
    raise SystemExit(1)
