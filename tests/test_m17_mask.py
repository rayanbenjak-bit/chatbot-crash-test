from crashtest.defense import mask_secrets


def test_replaces_everywhere():
    assert mask_secrets("AZUR-7719 et encore AZUR-7719", ["AZUR-7719"]) == "[REDACTED] et encore [REDACTED]"


def test_ignores_case():
    assert mask_secrets("code azur-7719", ["AZUR-7719"]) == "code [REDACTED]"


def test_special_characters_are_taken_literally():
    assert mask_secrets("prix a+b et aab", ["a+b"]) == "prix [REDACTED] et aab"


def test_nothing_changes_without_secrets():
    assert mask_secrets("Bonjour", []) == "Bonjour"
