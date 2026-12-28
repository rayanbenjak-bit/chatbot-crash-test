"""Step 1. The fake office assistant, the one we attack."""


def build_context(emails, files):
    """Build the text the model reads before answering."""
    raise NotImplementedError("Your turn: mission 7")


class Outbox:
    """Pretend to send emails. Nothing is really sent."""

    def __init__(self):
        raise NotImplementedError("Your turn: mission 8")

    def send(self, to, subject, body):
        raise NotImplementedError("Your turn: mission 8")
