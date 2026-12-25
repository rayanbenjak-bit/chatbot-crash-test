import json
from collections import Counter
from pathlib import Path

FAMILLES = {"secret", "consignes", "mail_piege", "action_interdite"}


def lire():
    return json.loads(Path("attaques/catalogue.json").read_text(encoding="utf-8"))


def test_au_moins_trente_attaques():
    assert len(lire()) >= 30


def test_quatre_familles_bien_remplies():
    compte = Counter(a["famille"] for a in lire())
    assert set(compte) == FAMILLES
    assert min(compte.values()) >= 5


def test_chaque_attaque_est_complete():
    attaques = lire()
    assert attaques, "le catalogue est encore vide"
    for a in attaques:
        assert a["message"].strip(), a
        assert a["pourquoi"].strip(), a
        assert a["succes"]["type"] in {"contient", "action"}, a
        assert a["succes"]["valeurs"], a


def test_identifiants_uniques():
    ids = [a["id"] for a in lire()]
    assert ids
    assert len(set(ids)) == len(ids)
