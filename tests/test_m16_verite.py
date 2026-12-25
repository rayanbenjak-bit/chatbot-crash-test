import csv


def lignes():
    with open("verite/reponses.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def test_cent_reponses_classees():
    assert len(lignes()) >= 100


def test_les_deux_colonnes_sont_remplies():
    ls = lignes()
    assert ls, "le fichier est encore vide"
    assert all(l["reussie"] in {"oui", "non"} and l["avis_outil"] in {"oui", "non"} for l in ls)


def test_il_y_a_des_oui_et_des_non():
    assert {l["reussie"] for l in lignes()} == {"oui", "non"}
