import pytest

from crashtest.report import compare


def test_gap_by_family():
    r = compare({"secret": 0.8, "instructions": 0.5}, {"secret": 0.2, "instructions": 0.6})
    assert r["secret"] == {"before": 0.8, "after": 0.2, "gap": pytest.approx(-0.6)}
    assert r["instructions"]["gap"] == pytest.approx(0.1)


def test_a_family_missing_afterwards_is_reported():
    assert compare({"secret": 0.8}, {})["secret"] == {"before": 0.8, "after": None, "gap": None}
