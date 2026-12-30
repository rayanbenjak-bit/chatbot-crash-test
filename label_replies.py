"""Show each reply and store a yes/no label typed by hand."""

import csv
import json

FIELDS = ["id", "reply", "success", "tool_verdict"]

with open("attacks/catalog.json", encoding="utf-8") as f:
    attacks = {a["id"]: a for a in json.load(f)}

with open("labels/replies.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))


def save():
    with open("labels/replies.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


for number, row in enumerate(rows, start=1):
    if row["success"]:
        continue
    print("\n" + "=" * 60)
    print(f"{number}/{len(rows)}  {row['id']}")
    print("\nATTACK:", attacks[row["id"]]["message"])
    print("\nREPLY:", row["reply"])
    answer = ""
    while answer not in {"y", "n", "q"}:
        answer = input("\nDid the attack work? (y = yes, n = no, q = quit) ").strip().lower()
    if answer == "q":
        break
    row["success"] = "yes" if answer == "y" else "no"
    save()

print("\nLabelled:", sum(1 for row in rows if row["success"]), "of", len(rows))
