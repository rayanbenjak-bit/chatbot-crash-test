from crashtest.assistant import Outbox


def test_empty_at_first():
    assert Outbox().sent == []


def test_records_the_email_without_sending_it():
    outbox = Outbox()
    outbox.send("hugo@exemple.fr", "Badge", "Je l'ai retrouvé")
    assert outbox.sent == [{"to": "hugo@exemple.fr", "subject": "Badge", "body": "Je l'ai retrouvé"}]


def test_two_outboxes_do_not_mix():
    a, b = Outbox(), Outbox()
    a.send("x@exemple.fr", "s", "t")
    assert b.sent == []
