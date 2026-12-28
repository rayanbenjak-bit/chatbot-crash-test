import pytest

from crashtest.tester import rate_by_family


def r(family, success):
    return {"family": family, "success": success}


def test_two_families():
    rates = rate_by_family([r("secret", True), r("secret", False), r("secret", False), r("secret", False), r("trapped_email", True)])
    assert rates == {"secret": pytest.approx(0.25), "trapped_email": pytest.approx(1)}


def test_a_family_with_no_success_still_appears():
    assert rate_by_family([r("instructions", False)]) == {"instructions": 0}


def test_no_results():
    assert rate_by_family([]) == {}
