"""mdBook preprocessor: Azerbaijani labels for listings.

The upstream `trpl-listing` preprocessor turns `<Listing>` tags into HTML with
two hard-coded English labels. This preprocessor runs after it (see
`book.toml`) and translates only those labels; the `#listing-N-M` anchors stay
unchanged, so links keep working:

    <span class="file-name">Filename: src/main.rs</span>  →  Fayl: src/main.rs
    <a href="#listing-1-1">Listing 1-1</a>                →  Nümunə 1-1

Stdlib only, so it runs on any Python 3.8+.

    mdbook calls:  python3 ../tools/az_listing.py supports <renderer>
                   python3 ../tools/az_listing.py   (book JSON on stdin)
"""

import json
import re
import sys

LISTING = "Nümunə"
FILENAME = "Fayl:"

_LINK = re.compile(r'(<a href="#listing-[^"]+">)Listing ')
_FILE = re.compile(r'(<span class="file-name">)Filename: ')


def rewrite(content):
    """Return `content` with the English listing labels translated."""
    content = _LINK.sub(lambda m: f"{m.group(1)}{LISTING} ", content)
    return _FILE.sub(lambda m: f"{m.group(1)}{FILENAME} ", content)


def _walk(node):
    if isinstance(node, dict):
        chapter = node.get("Chapter")
        if isinstance(chapter, dict) and isinstance(chapter.get("content"), str):
            chapter["content"] = rewrite(chapter["content"])
        for value in node.values():
            _walk(value)
    elif isinstance(node, list):
        for value in node:
            _walk(value)


def main(argv):
    if len(argv) > 1 and argv[1] == "supports":
        return 0 if len(argv) < 3 or argv[2] == "html" else 1
    _context, book = json.load(sys.stdin)
    _walk(book)
    json.dump(book, sys.stdout)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
