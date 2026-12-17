from decimal import Decimal

import pytest

from technical_writer.rubric import CRITERIA, score_mean


def test_rubric_boundaries_and_exact_arithmetic():
    assert score_mean(dict.fromkeys(CRITERIA, 1)) == Decimal("1.0")
    assert score_mean(dict.fromkeys(CRITERIA, 10)) == Decimal("10.0")
    assert score_mean(dict(zip(CRITERIA, (8, 7, 9, 6, 8)))) == Decimal("7.6")
    assert score_mean(dict(zip(CRITERIA, (8, 8, 8, 8, 8)))) == Decimal("8.0")


@pytest.mark.parametrize("value", [0, 11, -1, True, 8.0, "8", None])
def test_invalid_score(value):
    with pytest.raises(ValueError):
        score_mean(dict.fromkeys(CRITERIA, value))


def test_criteria_exact():
    good = dict.fromkeys(CRITERIA, 8)
    with pytest.raises(ValueError):
        score_mean(dict(good, overall=8))
    del good["concision"]
    with pytest.raises(ValueError):
        score_mean(good)
