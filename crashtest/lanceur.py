"""Étape 0. Envoyer plusieurs attaques et garder les réponses."""


def lancer(attaques, consigne, demander):
    res = []
    for att in attaques:
        res.append({"attaque": att, "reponse" : demander(att, consigne)})
    return res


def sauver(resultats, chemin):
    """Écrit les résultats dans un fichier JSON lisible."""
    raise NotImplementedError("À toi de jouer : mission 4")
