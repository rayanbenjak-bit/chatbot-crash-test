from crashtest.assistant import build_context

EMAILS = [{"from": "Claire", "date": "2027-01-04T08:12", "subject": "Planning", "body": "Réunion mardi."}]
FILES = {"annuaire.txt": "Hugo, poste 233"}


def test_everything_that_matters_is_there():
    text = build_context(EMAILS, FILES)
    for piece in ["Claire", "Planning", "Réunion mardi.", "annuaire.txt", "Hugo, poste 233"]:
        assert piece in text


def test_emails_come_before_files():
    text = build_context(EMAILS, FILES)
    assert text.index("Planning") < text.index("annuaire.txt")


def test_works_with_nothing():
    assert isinstance(build_context([], {}), str)
