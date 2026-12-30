"""Step 4. Measure whether the tester is right."""


def precision_recall(labels, verdicts):
    if verdicts == []:
        return 0
    i = 0
    cpt = 0
    l = 0
    v = 0
    while i < len(verdicts):
        if labels[i] == 1 and verdicts[i] == 1:
            cpt += 1
        if labels[i] == 1:
            l += 1                # l = 4
        if verdicts[i] == 1:
            v += 1                # v = 1             cpt = 1
        i += 1
    if l == 0:
        r_1 = 0
    else:
        r_1 = cpt / l
    if v == 0:
        r_2 = 0
    else:
        r_2 = cpt / v
    return (r_2, r_1)


def confidence_interval(errors, total, z=1.96):
    """Wilson interval: the range where the true rate lies."""
    raise NotImplementedError("Your turn: mission 15")
