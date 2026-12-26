"""Section 5 — Numerical Protocol (frozen)."""

from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class Protocol:
    """Frozen numerical protocol (Section 5)."""

    N: int = 16
    a: float = 0.25
    epsilon: float = 0.03
    E_ref: float = -2.9037
    dt: float = 0.05
    T: int = 2000
    singlet_projection: bool = True
    boundary: str = "open"

    def __post_init__(self):
        if self.N != 16:
            raise ValueError(f"N=16 frozen, got {self.N}")
        if abs(self.a - 0.25) > 1e-12:
            raise ValueError(f"a=0.25 frozen, got {self.a}")
        if abs(self.epsilon - 0.03) > 1e-12:
            raise ValueError(f"epsilon=0.03 frozen, got {self.epsilon}")
        if abs(self.E_ref - (-2.9037)) > 1e-6:
            raise ValueError(f"E_ref=-2.9037 frozen, got {self.E_ref}")
        if abs(self.dt - 0.05) > 1e-12:
            raise ValueError(f"dt=0.05 frozen, got {self.dt}")
        if self.T != 2000:
            raise ValueError(f"T=2000 frozen, got {self.T}")


@dataclass
class ConvergenceChecks:
    """Four mandatory convergence checks (Section 5.6)."""

    checks: List[str] = field(default_factory=lambda: [
        "dt", "projection_length", "initial_state", "grid_resolution",
    ])
    dt_threshold: float = 0.005
    projection_threshold: float = 1e-4
    initial_state_threshold: float = 0.005
    grid_threshold: float = 0.01


@dataclass
class BoxConfinement:
    """Box-confinement check (Section 5.2)."""

    threshold: float = 1e-6   # A2 (v0.6)

    def check(self, ratio: float) -> bool:
        """Return True if boundary/peak density is below threshold."""
        return ratio < self.threshold


@dataclass
class SolverRestarts:
    """Solver restart agreement (Section 5.7)."""

    n_restarts: int = 3
    spread_threshold: float = 0.005
