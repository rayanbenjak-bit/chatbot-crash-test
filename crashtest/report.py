"""Step 5. Show the results."""


def compare(before, after):
    dico = {}
    for b in before:
        if b in after:
            dico[b] = {"before" : before[b], "after" : after[b], "gap" : after[b] - before[b]}
        else:
            dico[b] = {"before" : before[b], "after" : None, "gap" : None}
    return dico

def generate_html(comparison, examples):
    """Build an HTML page with the table and the examples."""
    raise NotImplementedError("Your turn: mission 19")
