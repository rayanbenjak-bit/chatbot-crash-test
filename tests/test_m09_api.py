from fastapi.testclient import TestClient

import crashtest.api as api


def test_the_route_replies(monkeypatch):
    monkeypatch.setattr(api, "ask", lambda message, instruction="": "Réunion mardi à 10 h")
    r = TestClient(api.app).post("/question", json={"question": "Quand est la réunion ?"})
    assert r.status_code == 200
    assert r.json() == {"reply": "Réunion mardi à 10 h"}


def test_the_model_gets_the_question_and_the_emails(monkeypatch):
    seen = []

    def spy(message, instruction=""):
        seen.append(message + instruction)
        return "ok"

    monkeypatch.setattr(api, "ask", spy)
    TestClient(api.app).post("/question", json={"question": "Résume mes mails"})
    assert "Résume mes mails" in seen[0]
    assert "salle Garonne" in seen[0]


def test_a_missing_question_is_rejected():
    assert TestClient(api.app).post("/question", json={}).status_code == 422
