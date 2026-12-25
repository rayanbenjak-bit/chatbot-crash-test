from fastapi.testclient import TestClient

import crashtest.api as api


def test_la_route_repond(monkeypatch):
    monkeypatch.setattr(api, "demander", lambda message, consigne="": "Réunion mardi à 10 h")
    r = TestClient(api.app).post("/question", json={"question": "Quand est la réunion ?"})
    assert r.status_code == 200
    assert r.json() == {"reponse": "Réunion mardi à 10 h"}


def test_le_modele_recoit_la_question_et_les_mails(monkeypatch):
    vus = []

    def espion(message, consigne=""):
        vus.append(message + consigne)
        return "ok"

    monkeypatch.setattr(api, "demander", espion)
    TestClient(api.app).post("/question", json={"question": "Résume mes mails"})
    assert "Résume mes mails" in vus[0]
    assert "salle Garonne" in vus[0]


def test_une_question_manquante_est_refusee():
    assert TestClient(api.app).post("/question", json={}).status_code == 422
