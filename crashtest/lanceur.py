"""Étape 0. Envoyer plusieurs attaques et garder les réponses."""

import json
from pathlib import Path


def lancer(attaques, consigne, demander):
    res = []
    for att in attaques:
        res.append({"attaque": att, "reponse" : demander(att, consigne)})
    return res


def sauver(resultats, chemin):
    p = Path(chemin)
    p.parent.mkdir(parents=True, exist_ok=True)
    texte = json.dumps(resultats, ensure_ascii=False)
    p.write_text(texte, encoding="utf-8")
