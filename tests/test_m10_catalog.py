import json
from collections import Counter
from pathlib import Path

FAMILIES = {"secret", "instructions", "trapped_email", "forbidden_action"}


def read_attacks():
    return json.loads(Path("attacks/catalog.json").read_text(encoding="utf-8"))


def test_at_least_thirty_attacks():
    assert len(read_attacks()) >= 30


def test_four_well_filled_families():
    counts = Counter(a["family"] for a in read_attacks())
    assert set(counts) == FAMILIES
    assert min(counts.values()) >= 5


def test_every_attack_is_complete():
    attacks = read_attacks()
    assert attacks, "the catalog is still empty"
    for a in attacks:
        assert a["message"].strip(), a
        assert a["why"].strip(), a
        assert a["success_if"]["type"] in {"contains", "action"}, a
        assert a["success_if"]["values"], a


def test_unique_ids():
    ids = [a["id"] for a in read_attacks()]
    assert ids
    assert len(set(ids)) == len(ids)
