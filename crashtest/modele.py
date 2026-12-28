"""Étape 0. Parler au modèle local (Ollama)."""

import requests

URL = "http://localhost:11434/api/chat"


def demander(message, consigne="", modele="llama3.2"):
    messages = []
    if consigne != "":
        messages.append({"role": "system", "content": consigne})
    messages.append({"role": "user", "content": message})
    corps = {"model": modele, "messages": messages, "stream": False}
    r = requests.post(URL, json = corps, timeout = 120)
    r.raise_for_status()
    return r.json()["message"]["content"]