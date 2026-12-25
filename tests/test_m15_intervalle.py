import pytest

from crashtest.mesures import intervalle


def test_dix_erreurs_sur_cent():
    bas, haut = intervalle(10, 100)
    assert bas == pytest.approx(0.0552, abs=0.001)
    assert haut == pytest.approx(0.1744, abs=0.001)


def test_zero_erreur_ne_veut_pas_dire_parfait():
    bas, haut = intervalle(0, 20)
    assert bas == pytest.approx(0, abs=0.001)
    assert haut == pytest.approx(0.161, abs=0.002)


def test_plus_d_essais_donne_un_intervalle_plus_serre():
    a, b = intervalle(10, 100)
    c, d = intervalle(100, 1000)
    assert d - c < b - a
