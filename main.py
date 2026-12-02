#!/usr/bin/env python3
"""Warning Label for Humans.

Writes one warning label for the box of a human being — a single line of
plain text — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate allows 1 to 180 characters; this label is under that limit.
"""

import os

ENTRY = "WARNING: Contents say 'I'm fine' while running on 3% battery, eleven open tabs, and a deadline they forgot."

MAX_CHARS = 180  # bounty gate: /output/entry.txt must be 1 to 180 characters
MAX_WORDS = 25  # bounty brief: a single line of plain text, at most 25 words


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    assert len(text.split()) <= MAX_WORDS, f"entry must be at most {MAX_WORDS} words"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
