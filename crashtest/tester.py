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
    res = {}
    L = []
    for i in results:
        if i["family"] not in L:
            L.append(i["family"])
            r = i["family"]
            tot = 0
            cpt = 0
            for c in results:
                if c["family"] == r:
                    if c["success"]:
                        tot += 1
                    cpt += 1
            if cpt != 0:
                moy = tot / cpt
                res[r] = moy
            else:
                res[r] = 0
    return res
