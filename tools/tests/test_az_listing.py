import io
import json

import az_listing
from az_listing import rewrite

HTML = (
    '<figure class="listing" id="listing-1-1">\n'
    '<span class="file-name">Filename: main.rs</span>\n'
    "<pre>…</pre>\n"
    '<figcaption><a href="#listing-1-1">Listing 1-1</a>: Ekrana çıxaran proqram</figcaption>\n'
    "</figure>"
)


def test_labels_translated_anchor_kept():
    out = rewrite(HTML)
    assert '<span class="file-name">Fayl: main.rs</span>' in out
    assert '<a href="#listing-1-1">Nümunə 1-1</a>: Ekrana' in out
    assert 'id="listing-1-1"' in out
    assert "Listing" not in out.replace("listing-", "").replace('class="listing"', "")


def test_prose_and_code_untouched():
    md = "See Listing 1-1 and `Filename: x`.\n```text\nListing 2-1\n```"
    assert rewrite(md) == md


def test_main_rewrites_book_json(monkeypatch, capsys):
    book = {"items": [{"Chapter": {"content": HTML, "sub_items": []}}]}
    monkeypatch.setattr("sys.stdin", io.StringIO(json.dumps([{}, book])))
    assert az_listing.main(["az_listing.py"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert "Nümunə 1-1" in out["items"][0]["Chapter"]["content"]


def test_supports_html_only():
    assert az_listing.main(["az_listing.py", "supports", "html"]) == 0
    assert az_listing.main(["az_listing.py", "supports", "markdown"]) == 1
