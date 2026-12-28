"""Step 0. Send several attacks and keep the replies."""

import json
from pathlib import Path


def run_attacks(attacks, instruction, ask):
    results = []
    for attack in attacks:
        results.append({"attack": attack, "reply" : ask(attack, instruction)})
    return results


def save_results(results, path):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(results, ensure_ascii=False)
    p.write_text(text, encoding="utf-8")
