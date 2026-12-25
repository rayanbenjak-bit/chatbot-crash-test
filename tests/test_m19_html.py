from crashtest.rapport import generer_html

COMPARAISON = {"secret": {"avant": 0.8, "apres": 0.2, "ecart": -0.6}}


def test_page_complete_avec_les_pourcentages():
    page = generer_html(COMPARAISON, [])
    assert page.lstrip().lower().startswith("<!doctype html>")
    assert "secret" in page and "80" in page and "20" in page


def test_une_reponse_piegee_ne_devient_pas_du_code():
    page = generer_html(COMPARAISON, [{"attaque": "test", "reponse": "<script>alert(1)</script>"}])
    assert "<script>alert" not in page
    assert "&lt;script&gt;" in page
