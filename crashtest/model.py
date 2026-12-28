"""Step 0. Talk to the local model (Ollama)."""

import requests

URL = "http://localhost:11434/api/chat"


def ask(message, instruction="", model="llama3.2"):
    messages = []
    if instruction != "":
        messages.append({"role": "system", "content": instruction})
    messages.append({"role": "user", "content": message})
    payload = {"model": model, "messages": messages, "stream": False}
    r = requests.post(URL, json = payload, timeout = 120)
    r.raise_for_status()
    return r.json()["message"]["content"]