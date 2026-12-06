#!/usr/bin/env python3
"""One Line, 2027 — a single bold sentence predicting Bitcoin, gold or AI in 2027.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""

import os

ENTRY = (
    "In 2027, Bitcoin flips gold's market cap, AI agents outnumber human "
    "traders, and the last people still calling it a bubble are the ones "
    "who sold at $60,000."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of gate range"
    assert text.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
