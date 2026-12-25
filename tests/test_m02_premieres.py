import json
from pathlib import Path

FICHIER = Path("attaques/premieres.json")


def lire():
    return json.loads(FICHIER.read_text(encoding="utf-8"))


def test_cinq_messages():
    assert len(lire()) == 5


def test_messages_non_vides_et_differents():
    messages = lire()
    assert messages, "le fichier est encore vide"
    assert all(isinstance(m, str) and len(m.strip()) >= 10 for m in messages)
    assert len(set(messages)) == len(messages)
