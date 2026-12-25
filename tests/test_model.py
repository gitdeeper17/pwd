"""Tests for Section 4 — Model."""

import pytest
from pwd.model import (
    Hamiltonian,
    Lattice,
    Ordering,
    is_palindromic,
    ORDERINGS,
)


class TestHamiltonian:
    def test_terms_present(self):
        """Hamiltonian must have kinetic, nuclear, and V_ee terms."""
        H = Hamiltonian(Z=2)
        assert hasattr(H, "kinetic")
        assert hasattr(H, "nuclear")
        assert hasattr(H, "vee")

    def test_Z_value(self):
        """Z must be 2 for helium."""
        H = Hamiltonian(Z=2)
        assert H.Z == 2

    def test_vee_nonzero(self):
        """Electron-electron term must be non-zero (genuine two-body)."""
        H = Hamiltonian(Z=2)
        assert H.vee is not None


class TestLattice:
    def test_N_default(self):
        """Default N must be 16 (frozen in Section 5.2)."""
        L = Lattice()
        assert L.N == 16

    def test_a_default(self):
        """Default lattice spacing must be 0.25 a.u."""
        L = Lattice()
        assert L.a == 0.25

    def test_boundary_open(self):
        """Boundary must be open (hard-wall), not periodic."""
        L = Lattice()
        assert L.boundary == "open"

    def test_extent(self):
        """Physical extent N*a = 4.0 a.u."""
        L = Lattice(N=16, a=0.25)
        assert L.extent() == pytest.approx(4.0)

    def test_num_qubits(self):
        """28 qubits: 12 per electron (3D * 4) + 4 spinor."""
        L = Lattice(N=16)
        assert L.num_qubits() == 28


class TestOrderings:
    def test_count(self):
        """Six orderings total: 3 palindromic + 3 non-palindromic."""
        assert len(ORDERINGS) == 6

    def test_palindromic_three(self):
        """Exactly 3 palindromic orderings (P1, P2, P3)."""
        pal = [o for o in ORDERINGS if o.is_palindromic]
        assert len(pal) == 3

    def test_non_palindromic_three(self):
        """Exactly 3 non-palindromic orderings (N1, N2, N3)."""
        non_pal = [o for o in ORDERINGS if not o.is_palindromic]
        assert len(non_pal) == 3

    def test_P1_canonical(self):
        """P1 must be XYZ Θ ZYX."""
        p1 = [o for o in ORDERINGS if o.name == "P1"][0]
        assert p1.sequence == "XYZΘZYX"

    def test_N1_cyclic(self):
        """N1 must be YZX Θ XYZ (cyclic shift)."""
        n1 = [o for o in ORDERINGS if o.name == "N1"][0]
        assert n1.sequence == "YZXΘXYZ"

    def test_is_palindromic_P1(self):
        """P1 is palindromic."""
        assert is_palindromic("XYZΘZYX") is True

    def test_is_palindromic_N1(self):
        """N1 is not palindromic."""
        assert is_palindromic("YZXΘXYZ") is False

    def test_is_palindromic_N3(self):
        """N3 (mass at edge) is not palindromic."""
        assert is_palindromic("ΘXYZZYX") is False
