"""Tests for Section 3.3 — Falsification criteria and verdict."""

import pytest
from pwd.verdict import (
    Verdict,
    F_nec,
    F_suf,
    F_none,
    Outcome,
)


class TestFalsificationCriteria:
    def test_f_nec_satisfied(self):
        """F-nec satisfied when non-palindromic passes S1 ∧ S2 and within ε."""
        # Non-palindromic ordering N1 passes everything
        result = F_nec(ordering_pass={"N1": True}, energy_ok={"N1": True})
        assert result is True

    def test_f_nec_not_satisfied(self):
        """F-nec not satisfied when no non-palindromic ordering passes."""
        result = F_nec(ordering_pass={"N1": False}, energy_ok={"N1": False})
        assert result is False

    def test_f_suf_satisfied(self):
        """F-suf satisfied when palindromic fails S1 ∧ S2 or exceeds ε."""
        result = F_suf(ordering_pass={"P2": False}, energy_ok={"P2": True})
        assert result is True

    def test_f_suf_not_satisfied(self):
        """F-suf not satisfied when all palindromic orderings pass."""
        result = F_suf(ordering_pass={"P1": True, "P2": True, "P3": True},
                       energy_ok={"P1": True, "P2": True, "P3": True})
        assert result is False

    def test_f_none_satisfied(self):
        """F-none satisfied when neither F-nec nor F-suf is triggered."""
        result = F_none(nec=False, suf=False)
        assert result is True

    def test_f_none_not_satisfied(self):
        """F-none not satisfied when either F-nec or F-suf is triggered."""
        result = F_none(nec=True, suf=False)
        assert result is False


class TestOutcome:
    def test_outcome_A(self):
        """Outcome A: necessity falsified (nec=True, suf=False)."""
        V = Verdict(nec=True, suf=False)
        assert V.outcome() == Outcome.A

    def test_outcome_B(self):
        """Outcome B: sufficiency falsified (nec=False, suf=True)."""
        V = Verdict(nec=False, suf=True)
        assert V.outcome() == Outcome.B

    def test_outcome_C(self):
        """Outcome C: both falsified (nec=True, suf=True)."""
        V = Verdict(nec=True, suf=True)
        assert V.outcome() == Outcome.C

    def test_outcome_D(self):
        """Outcome D: H₁ survives (nec=False, suf=False)."""
        V = Verdict(nec=False, suf=False)
        assert V.outcome() == Outcome.D


class TestPublishability:
    def test_all_outcomes_publishable(self):
        """All outcomes A, B, C, D are publishable."""
        for nec, suf in [(True, False), (False, True), (True, True), (False, False)]:
            V = Verdict(nec=nec, suf=suf)
            assert V.is_publishable() is True

    def test_inconclusive_not_a_verdict(self):
        """Inconclusive is a separate verdict, not falsified."""
        V = Verdict(nec=False, suf=False, inconclusive=True)
        assert V.is_publishable() is False
