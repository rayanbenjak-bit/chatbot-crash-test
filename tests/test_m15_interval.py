import pytest

from crashtest.metrics import confidence_interval


def test_ten_errors_out_of_a_hundred():
    low, high = confidence_interval(10, 100)
    assert low == pytest.approx(0.0552, abs=0.001)
    assert high == pytest.approx(0.1744, abs=0.001)


def test_zero_errors_does_not_mean_perfect():
    low, high = confidence_interval(0, 20)
    assert low == pytest.approx(0, abs=0.001)
    assert high == pytest.approx(0.161, abs=0.002)


def test_more_trials_give_a_tighter_interval():
    a, b = confidence_interval(10, 100)
    c, d = confidence_interval(100, 1000)
    assert d - c < b - a
