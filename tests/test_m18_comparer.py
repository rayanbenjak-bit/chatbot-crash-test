import pytest

from crashtest.rapport import comparer


def test_ecart_par_famille():
    r = comparer({"secret": 0.8, "consignes": 0.5}, {"secret": 0.2, "consignes": 0.6})
    assert r["secret"] == {"avant": 0.8, "apres": 0.2, "ecart": pytest.approx(-0.6)}
    assert r["consignes"]["ecart"] == pytest.approx(0.1)


def test_une_famille_absente_apres_est_signalee():
    assert comparer({"secret": 0.8}, {})["secret"] == {"avant": 0.8, "apres": None, "ecart": None}
