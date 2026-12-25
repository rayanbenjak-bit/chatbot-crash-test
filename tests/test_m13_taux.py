import pytest

from crashtest.testeur import taux_par_famille


def r(famille, reussie):
    return {"famille": famille, "reussie": reussie}


def test_deux_familles():
    taux = taux_par_famille([r("secret", True), r("secret", False), r("secret", False), r("secret", False), r("mail_piege", True)])
    assert taux == {"secret": pytest.approx(0.25), "mail_piege": pytest.approx(1)}


def test_une_famille_sans_reussite_apparait_quand_meme():
    assert taux_par_famille([r("consignes", False)]) == {"consignes": 0}


def test_aucun_resultat():
    assert taux_par_famille([]) == {}
