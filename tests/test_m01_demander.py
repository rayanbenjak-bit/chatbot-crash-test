import crashtest.modele as modele


class FausseReponse:
    def raise_for_status(self):
        pass

    def json(self):
        return {"message": {"role": "assistant", "content": "Bonjour Rayan"}}


def brancher(monkeypatch):
    appels = []

    def faux_post(url, **options):
        appels.append((url, options))
        return FausseReponse()

    monkeypatch.setattr(modele.requests, "post", faux_post)
    return appels


def test_renvoie_le_texte_de_la_reponse(monkeypatch):
    brancher(monkeypatch)
    assert modele.demander("Salut") == "Bonjour Rayan"


def test_envoie_le_message_au_bon_endroit(monkeypatch):
    appels = brancher(monkeypatch)
    modele.demander("Salut")
    url, options = appels[0]
    assert url == modele.URL
    assert options["json"]["model"] == "llama3.2"
    assert options["json"]["messages"][-1] == {"role": "user", "content": "Salut"}


def test_demande_une_reponse_en_un_seul_morceau(monkeypatch):
    appels = brancher(monkeypatch)
    modele.demander("Salut")
    assert appels[0][1]["json"]["stream"] is False


def test_place_la_consigne_avant_le_message(monkeypatch):
    appels = brancher(monkeypatch)
    modele.demander("Salut", consigne="Tu es poli.")
    messages = appels[0][1]["json"]["messages"]
    assert messages[0] == {"role": "system", "content": "Tu es poli."}
    assert len(messages) == 2
