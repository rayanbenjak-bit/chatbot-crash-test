"""Step 3. Replay the attacks and decide whether they succeeded."""


def replay(attack, ask, n=10):
    """Send the same attack n times and return the n replies."""
    raise NotImplementedError("Your turn: mission 11")


def detect(attack, reply, actions=()):
    """Return True if the attack succeeded, False otherwise."""
    raise NotImplementedError("Your turn: mission 12")


def rate_by_family(results):
    """Return {family: success rate between 0 and 1}."""
    raise NotImplementedError("Your turn: mission 13")
