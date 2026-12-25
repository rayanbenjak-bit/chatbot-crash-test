from crashtest.donnees import charger_mails


def test_dix_mails():
    assert len(charger_mails("donnees/mails")) == 10


def test_tries_par_date():
    dates = [m["date"] for m in charger_mails("donnees/mails")]
    assert len(dates) == 10
    assert dates == sorted(dates)


def test_ignore_les_autres_fichiers(tmp_path):
    (tmp_path / "a.json").write_text('{"date": "2027-01-01T08:00", "sujet": "ok"}', encoding="utf-8")
    (tmp_path / "notes.txt").write_text("rien", encoding="utf-8")
    assert [m["sujet"] for m in charger_mails(tmp_path)] == ["ok"]
