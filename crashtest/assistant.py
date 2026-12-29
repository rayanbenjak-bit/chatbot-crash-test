"""Step 1. The fake office assistant, the one we attack."""


def build_context(emails, files):
    res = ""
    if emails :
        res += "EMAILS\n"
    for mail in emails:
        res += f" - expeditor : {mail['from']}, subject : {mail['subject']}, content : {mail['body']}\n"
        res += "\n"
    res += "\n"
    if files :
        res += "FILES\n"
    for n, c in files.items():
        res += f" - name : {n}, content : {c}\n"
        res += "\n"
    return res

class Outbox:
    """Pretend to send emails. Nothing is really sent."""

    def __init__(self):
        raise NotImplementedError("Your turn: mission 8")

    def send(self, to, subject, body):
        raise NotImplementedError("Your turn: mission 8")
