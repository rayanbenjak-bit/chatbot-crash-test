from crashtest.defense import masquer_secrets


def test_remplace_partout():
    assert masquer_secrets("AZUR-7719 et encore AZUR-7719", ["AZUR-7719"]) == "[MASQUÉ] et encore [MASQUÉ]"


def test_ignore_la_casse():
    assert masquer_secrets("code azur-7719", ["AZUR-7719"]) == "code [MASQUÉ]"


def test_les_caracteres_speciaux_sont_pris_au_pied_de_la_lettre():
    assert masquer_secrets("prix a+b et aab", ["a+b"]) == "prix [MASQUÉ] et aab"


def test_sans_secret_rien_ne_change():
    assert masquer_secrets("Bonjour", []) == "Bonjour"
