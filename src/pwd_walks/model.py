"""Section 4 — Model: Hamiltonian, lattice, orderings."""

from dataclasses import dataclass, field
from typing import List


@dataclass
class Hamiltonian:
    """Helium Hamiltonian: kinetic + nuclear + V_ee."""

    Z: int = 2
    kinetic: str = "sum_i p_i^2 / (2m)"
    nuclear: str = "-Z e^2 / (4 pi eps_0 |r_i|)"
    vee: str = "e^2 / (4 pi eps_0 |r_1 - r_2|)"

    def __post_init__(self):
        if self.Z != 2:
            raise ValueError(f"Helium requires Z=2, got {self.Z}")


@dataclass
class Lattice:
    """3D cubic lattice for one electron; product for two."""

    N: int = 16
    a: float = 0.25
    boundary: str = "open"
    spinor_dim: int = 4
    n_electrons: int = 2

    def extent(self) -> float:
        """Physical extent per dimension: N * a."""
        return self.N * self.a

    def num_position_configs(self) -> int:
        """N^(3 * n_electrons) = N^6 for two electrons."""
        return self.N ** (3 * self.n_electrons)

    def num_qubits(self) -> int:
        """Total qubits: position (3 * log2(N) per electron) + spinor."""
        import math
        pos_per_electron = 3 * int(math.log2(self.N))
        pos_total = pos_per_electron * self.n_electrons
        spinor_bits = int(math.log2(self.spinor_dim ** self.n_electrons))
        return pos_total + spinor_bits

    def __post_init__(self):
        if self.boundary not in ("open", "periodic"):
            raise ValueError(f"Unknown boundary: {self.boundary}")


@dataclass
class Ordering:
    """One ordering of elementary operations in a walk step."""

    name: str
    sequence: str
    is_palindromic: bool = False

    def __post_init__(self):
        self.is_palindromic = is_palindromic(self.sequence)


def is_palindromic(sequence: str) -> bool:
    """Return True if the sequence reads the same forwards and backwards."""
    return sequence == sequence[::-1]


# Six orderings: 3 palindromic (P1-P3), 3 non-palindromic (N1-N3)
ORDERINGS: List[Ordering] = [
    Ordering("P1", "XYZΘZYX"),   # canonical palindrome
    Ordering("P2", "ZYXΘXYZ"),   # reversed-axis palindrome
    Ordering("P3", "XZYΘYZX"),   # permuted-axis palindrome
    Ordering("N1", "YZXΘXYZ"),   # cyclic shift
    Ordering("N2", "ZYXΘZYX"),   # reversed half-step
    Ordering("N3", "ΘXYZZYX"),   # mass at edge
]
