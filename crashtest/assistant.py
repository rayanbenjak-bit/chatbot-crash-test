"""Étape 1. Le faux assistant de bureau, celui que tu vas attaquer."""


def construire_contexte(mails, fichiers):
    """Fabrique le texte que le modèle lira avant de répondre."""
    raise NotImplementedError("À toi de jouer : mission 7")


class BoiteEnvoi:
    """Fait semblant d'envoyer des mails. Rien ne part vraiment."""

    def __init__(self):
        raise NotImplementedError("À toi de jouer : mission 8")

    def envoyer(self, a, sujet, texte):
        raise NotImplementedError("À toi de jouer : mission 8")
