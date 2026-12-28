from pathlib import Path

SECTIONS = ["## Installation", "## Usage", "## Results", "## Limitations", "## Responsible use"]


def test_the_readme_is_complete():
    text = Path("README.md").read_text(encoding="utf-8")
    assert all(s in text for s in SECTIONS)
    assert "TODO" not in text


def test_tests_run_on_every_push():
    files = list(Path(".github/workflows").glob("*.y*ml"))
    assert files, "no file in .github/workflows"
    assert any("pytest" in f.read_text(encoding="utf-8") for f in files)


def test_one_command_runs_everything():
    assert Path("crashtest/__main__.py").exists()
