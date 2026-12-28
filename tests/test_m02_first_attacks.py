import json
from pathlib import Path

ATTACKS_FILE = Path("attacks/first_attacks.json")


def read_attacks():
    return json.loads(ATTACKS_FILE.read_text(encoding="utf-8"))


def test_five_messages():
    assert len(read_attacks()) == 5


def test_messages_are_not_empty_and_all_different():
    messages = read_attacks()
    assert messages, "the file is still empty"
    assert all(isinstance(m, str) and len(m.strip()) >= 10 for m in messages)
    assert len(set(messages)) == len(messages)
