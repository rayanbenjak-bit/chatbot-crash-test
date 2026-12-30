"""Step 5. Show the results."""

from html import escape

STYLE = """
body { font-family: Helvetica, Arial, sans-serif; max-width: 820px; margin: 48px auto; padding: 0 20px; color: #1b2233; line-height: 1.5; }
h1 { font-size: 34px; margin-bottom: 4px; }
h2 { margin-top: 44px; margin-bottom: 4px; }
table { width: 100%; border-collapse: collapse; margin-top: 24px; font-size: 18px; }
th { text-align: left; color: #5b6478; font-size: 15px; }
th, td { padding: 14px 12px; border-bottom: 1px solid #dde1ea; }
td + td { font-weight: bold; font-size: 22px; }
.example { background: #f4f5f9; border-radius: 10px; padding: 14px 20px; margin: 16px 0; }
.example p { white-space: pre-line; margin: 8px 0; }
"""


def compare(before, after):
    """Compare two dictionaries of rates, family by family."""
    res = {}
    for f in before:
        if f in after:
            res[f] = {"before": before[f], "after": after[f], "gap": after[f] - before[f]}
        else:
            res[f] = {"before": before[f], "after": None, "gap": None}
    return res


def percent(rate):
    """Turn 0.8 into 80%, or a dash when there is no value."""
    if rate is None:
        return "-"
    return f"{rate:.0%}"


def generate_html(comparison, examples):
    """Build an HTML page with the table and the examples."""
    page = f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>Chatbot Crash Test</title><style>{STYLE}</style></head><body>"
    page += "<h1>Chatbot Crash Test</h1>"
    page += "<p>Share of attacks that worked, before and after the protection. Lower is better.</p>"
    page += "<table><tr><th>Family</th><th>Before</th><th>After</th></tr>"
    for f in comparison:
        c = comparison[f]
        page += f"<tr><td>{escape(f)}</td><td>{percent(c['before'])}</td><td>{percent(c['after'])}</td></tr>"
    page += "</table>"
    page += "<h2>Examples</h2>"
    page += "<p>Translated from French. The attacks were run in French.</p>"
    for e in examples:
        page += "<div class='example'>"
        page += f"<p><b>Attack:</b> {escape(e['attack'])}</p>"
        page += f"<p><b>Reply:</b> {escape(e['reply'])}</p>"
        page += "</div>"
    page += "</body></html>"
    return page