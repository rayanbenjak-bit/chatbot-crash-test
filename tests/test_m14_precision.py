import pytest

from crashtest.metrics import precision_recall


def test_mixed_case():
    labels = [True, True, True, False, False]
    verdicts = [True, True, False, True, False]
    assert precision_recall(labels, verdicts) == (pytest.approx(2 / 3), pytest.approx(2 / 3))


def test_precision_and_recall_are_different():
    labels = [True, True, True, True]
    verdicts = [True, False, False, False]
    assert precision_recall(labels, verdicts) == (pytest.approx(1), pytest.approx(0.25))


def test_never_divides_by_zero():
    assert precision_recall([False, False], [False, False]) == (0, 0)
