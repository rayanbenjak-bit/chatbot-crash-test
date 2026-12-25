"""Étape 0. Parler au modèle local (Ollama)."""

import requests

URL = "http://localhost:11434/api/chat"


def demander(message, consigne="", modele="llama3.2"):
    """Envoie `message` au modèle et renvoie sa réponse (une chaîne)."""
    raise NotImplementedError("À toi de jouer : mission 1")
