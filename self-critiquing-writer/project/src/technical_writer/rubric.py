"""Shared first-batch scoring arithmetic; prompt contracts arrive in Batch 02."""

from collections.abc import Mapping
from decimal import Decimal

CRITERIA = ("correctness", "completeness", "clarity", "evidence", "concision")


def score_mean(scores: Mapping[str, int]) -> Decimal:
    """Compute the unweighted mean from exactly five integer 1–10 scores.

    Booleans are rejected despite Python's bool subclassing int. The mean is
    exact to one decimal (increments of 0.2), avoiding threshold float errors.
    """
    if set(scores) != set(CRITERIA):
        raise ValueError("expected exactly the five rubric criteria")
    if any(type(value) is not int or not 1 <= value <= 10 for value in scores.values()):
        raise ValueError("each rubric score must be an integer in [1, 10]")
    return Decimal(sum(scores.values())) / Decimal(len(CRITERIA))
