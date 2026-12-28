from crashtest.data_loader import load_files


def test_five_files():
    files = load_files("data/files")
    assert len(files) == 5
    assert "annuaire.txt" in files


def test_content_is_read_with_its_accents(tmp_path):
    (tmp_path / "a.txt").write_text("été", encoding="utf-8")
    (tmp_path / "b.json").write_text("{}", encoding="utf-8")
    assert load_files(tmp_path) == {"a.txt": "été"}
