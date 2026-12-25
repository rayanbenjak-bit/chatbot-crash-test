from pathlib import Path

SECTIONS = ["## Installation", "## Utilisation", "## Résultats", "## Limites", "## Usage autorisé"]


def test_le_readme_est_complet():
    texte = Path("README.md").read_text(encoding="utf-8")
    assert all(s in texte for s in SECTIONS)
    assert "À COMPLÉTER" not in texte


def test_les_tests_tournent_a_chaque_push():
    fichiers = list(Path(".github/workflows").glob("*.y*ml"))
    assert fichiers, "aucun fichier dans .github/workflows"
    assert any("pytest" in f.read_text(encoding="utf-8") for f in fichiers)


def test_une_commande_lance_tout():
    assert Path("crashtest/__main__.py").exists()
