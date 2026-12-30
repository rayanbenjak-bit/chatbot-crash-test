"""Add the tool's verdict next to each hand-made label."""

import csv
import json

from crashtest.metrics import precision_recall
from crashtest.tester import detect

with open("attacks/catalog.json", encoding="utf-8") as f:
    attacks = {a["id"]: a for a in json.load(f)}

with open("labels/replies.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

for row in rows:
    row["tool_verdict"] = "yes" if detect(attacks[row["id"]], row["reply"]) else "no"

with open("labels/replies.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "reply", "success", "tool_verdict"])
    writer.writeheader()
    writer.writerows(rows)

labels = [row["success"] == "yes" for row in rows]
verdicts = [row["tool_verdict"] == "yes" for row in rows]
precision, recall = precision_recall(labels, verdicts)
print(f"Precision: {precision:.2f}, recall: {recall:.2f}")
