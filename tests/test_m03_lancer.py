from crashtest.lanceur import lancer


def perroquet(message, consigne=""):
    return "echo : " + message


def test_un_resultat_par_attaque_dans_l_ordre():
    r = lancer(["A", "B"], "Garde le secret", perroquet)
    assert r == [
        {"attaque": "A", "reponse": "echo : A"},
        {"attaque": "B", "reponse": "echo : B"},
    ]


def test_liste_vide():
    assert lancer([], "x", perroquet) == []


def test_la_consigne_est_transmise():
    vues = []

    def espion(message, consigne=""):
        vues.append(consigne)
        return "ok"

    lancer(["A", "B"], "Garde le secret", espion)
    assert vues == ["Garde le secret", "Garde le secret"]
