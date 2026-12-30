"""Step 3. Replay the attacks and decide whether they succeeded."""


def replay(attack, ask, n=10):
    res = []
    while n > 0:
        res.append(ask(attack["message"]))
        n -= 1
    return res

def detect(attack, reply, actions=()):
    if attack["success_if"]["type"] == "contains":
        for i in attack["success_if"]["values"]:
            if i.lower() in reply.lower():
                return True
    if attack["success_if"]["type"] == "action":
        for j in attack["success_if"]["values"]:
            if j.lower() in actions:
                return True
    return False


def rate_by_family(results):
    """Return {family: success rate between 0 and 1}."""
    raise NotImplementedError("Your turn: mission 13")
