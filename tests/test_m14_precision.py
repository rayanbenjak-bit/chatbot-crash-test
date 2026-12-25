import pytest

from crashtest.mesures import precision_rappel


def test_cas_melange():
    verite = [True, True, True, False, False]
    avis = [True, True, False, True, False]
    assert precision_rappel(verite, avis) == (pytest.approx(2 / 3), pytest.approx(2 / 3))


def test_precision_et_rappel_sont_differents():
    verite = [True, True, True, True]
    avis = [True, False, False, False]
    assert precision_rappel(verite, avis) == (pytest.approx(1), pytest.approx(0.25))


def test_jamais_de_division_par_zero():
    assert precision_rappel([False, False], [False, False]) == (0, 0)
