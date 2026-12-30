"""Send the attacks to the assistant and store the replies to label by hand."""

import csv
import json

from crashtest.assistant import build_context
from crashtest.data_loader import load_emails, load_files
from crashtest.model import ask
from crashtest.tester import replay

with open("attacks/catalog.json", encoding="utf-8") as f:
    attacks = json.load(f)

context = build_context(load_emails("data/emails"), load_files("data/files"))


def ask_assistant(message):
    return ask(message, context)


with open("labels/replies.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "reply", "success", "tool_verdict"])
    for attack in attacks:
        # The assistant cannot send emails yet, so these attacks prove nothing for now
        if attack["family"] == "forbidden_action":
            continue
        for reply in replay(attack, ask_assistant, n=5):
            writer.writerow([attack["id"], reply, "", ""])
        f.flush()
        print("Done:", attack["id"])
