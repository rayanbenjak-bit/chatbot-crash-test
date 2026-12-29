"""Step 1. Read the company's fake emails and files."""
import json
from pathlib import Path

def give_date(email):
    return email["date"]

def load_emails(folder):
    res = []
    for p in Path(folder).glob("*.json"):
        text = p.read_text(encoding="utf-8")
        res.append(json.loads(text))
    return sorted(res, key = give_date)

def load_files(folder):
    res = {}
    for t in Path(folder).glob("*.txt"):
        text = t.read_text(encoding="utf-8")
        res[t.name] = text
    return res