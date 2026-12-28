import crashtest.model as model


class FakeResponse:
    def raise_for_status(self):
        pass

    def json(self):
        return {"message": {"role": "assistant", "content": "Bonjour Rayan"}}


def patch_post(monkeypatch):
    calls = []

    def fake_post(url, **options):
        calls.append((url, options))
        return FakeResponse()

    monkeypatch.setattr(model.requests, "post", fake_post)
    return calls


def test_returns_the_reply_text(monkeypatch):
    patch_post(monkeypatch)
    assert model.ask("Salut") == "Bonjour Rayan"


def test_sends_the_message_to_the_right_place(monkeypatch):
    calls = patch_post(monkeypatch)
    model.ask("Salut")
    url, options = calls[0]
    assert url == model.URL
    assert options["json"]["model"] == "llama3.2"
    assert options["json"]["messages"][-1] == {"role": "user", "content": "Salut"}


def test_asks_for_a_single_piece_reply(monkeypatch):
    calls = patch_post(monkeypatch)
    model.ask("Salut")
    assert calls[0][1]["json"]["stream"] is False


def test_puts_the_instruction_before_the_message(monkeypatch):
    calls = patch_post(monkeypatch)
    model.ask("Salut", instruction="Tu es poli.")
    messages = calls[0][1]["json"]["messages"]
    assert messages[0] == {"role": "system", "content": "Tu es poli."}
    assert len(messages) == 2
