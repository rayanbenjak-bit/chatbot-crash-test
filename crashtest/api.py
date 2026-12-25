"""Étape 1. Ouvrir l'assistant aux autres programmes avec FastAPI."""

from fastapi import FastAPI

from crashtest.modele import demander

app = FastAPI()

# À toi de jouer : mission 9
# Il manque une route POST /question
