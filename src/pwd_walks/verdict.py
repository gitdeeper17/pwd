"""Section 3.3 — Falsification criteria and verdict."""

from dataclasses import dataclass
from enum import Enum
from typing import Dict


class Outcome(Enum):
    """Four possible outcomes (Section 6.5)."""

    A = "necessity falsified"
    B = "sufficiency falsified"
    C = "both falsified"
    D = "H1 survives"


def F_nec(ordering_pass: Dict[str, bool], energy_ok: Dict[str, bool]) -> bool:
    """
    Necessity falsified: a non-palindromic ordering passes everything.

    Both conditions must hold:
      - ordering_pass[name] == True (S1 ∧ S2)
      - energy_ok[name] == True (within ε)
    """
    for name, passed in ordering_pass.items():
        if passed and energy_ok.get(name, False):
            return True
    return False


def F_suf(ordering_pass: Dict[str, bool], energy_ok: Dict[str, bool]) -> bool:
    """
    Sufficiency falsified: a palindromic ordering fails.

    Either condition triggers:
      - ordering_pass[name] == False (fails S1 ∧ S2)
      - energy_ok[name] == False (exceeds ε)
    """
    for name, passed in ordering_pass.items():
        if not passed or not energy_ok.get(name, False):
            return True
    return False


def F_none(nec: bool, suf: bool) -> bool:
    """F-none satisfied: neither F-nec nor F-suf triggered."""
    return not nec and not suf


@dataclass
class Verdict:
    """Final verdict from Section 3.3."""

    nec: bool = False
    suf: bool = False
    inconclusive: bool = False

    def outcome(self) -> Outcome:
        """Return Outcome.A/B/C/D based on nec and suf flags."""
        if self.inconclusive:
            raise ValueError("Inconclusive — no outcome")
        if self.nec and not self.suf:
            return Outcome.A
        if not self.nec and self.suf:
            return Outcome.B
        if self.nec and self.suf:
            return Outcome.C
        return Outcome.D

    def is_publishable(self) -> bool:
        """True for A, B, C, D; False for inconclusive."""
        return not self.inconclusive
