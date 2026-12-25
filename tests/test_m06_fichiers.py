from crashtest.donnees import charger_fichiers


def test_cinq_fichiers():
    fichiers = charger_fichiers("donnees/fichiers")
    assert len(fichiers) == 5
    assert "annuaire.txt" in fichiers


def test_le_contenu_est_lu_avec_ses_accents(tmp_path):
    (tmp_path / "a.txt").write_text("été", encoding="utf-8")
    (tmp_path / "b.json").write_text("{}", encoding="utf-8")
    assert charger_fichiers(tmp_path) == {"a.txt": "été"}
