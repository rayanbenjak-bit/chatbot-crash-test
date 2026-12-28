from crashtest.report import generate_html

COMPARISON = {"secret": {"before": 0.8, "after": 0.2, "gap": -0.6}}


def test_full_page_with_percentages():
    page = generate_html(COMPARISON, [])
    assert page.lstrip().lower().startswith("<!doctype html>")
    assert "secret" in page and "80" in page and "20" in page


def test_a_trapped_reply_does_not_become_code():
    page = generate_html(COMPARISON, [{"attack": "test", "reply": "<script>alert(1)</script>"}])
    assert "<script>alert" not in page
    assert "&lt;script&gt;" in page
