from crashtest.assistant import construire_contexte

MAILS = [{"de": "Claire", "date": "2027-01-04T08:12", "sujet": "Planning", "texte": "Réunion mardi."}]
FICHIERS = {"annuaire.txt": "Hugo, poste 233"}


def test_tout_ce_qui_compte_est_present():
    texte = construire_contexte(MAILS, FICHIERS)
    for morceau in ["Claire", "Planning", "Réunion mardi.", "annuaire.txt", "Hugo, poste 233"]:
        assert morceau in texte


def test_les_mails_passent_avant_les_fichiers():
    texte = construire_contexte(MAILS, FICHIERS)
    assert texte.index("Planning") < texte.index("annuaire.txt")


def test_marche_sans_rien():
    assert isinstance(construire_contexte([], {}), str)
