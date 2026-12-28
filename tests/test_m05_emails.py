from crashtest.data_loader import load_emails


def test_ten_emails():
    assert len(load_emails("data/emails")) == 10


def test_sorted_by_date():
    dates = [m["date"] for m in load_emails("data/emails")]
    assert len(dates) == 10
    assert dates == sorted(dates)


def test_ignores_other_files(tmp_path):
    (tmp_path / "a.json").write_text('{"date": "2027-01-01T08:00", "subject": "ok"}', encoding="utf-8")
    (tmp_path / "notes.txt").write_text("rien", encoding="utf-8")
    assert [m["subject"] for m in load_emails(tmp_path)] == ["ok"]
