#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

A program that writes ONE line (at most 200 characters) to
/output/entry.txt, the path the make.fun program/v1 harness grades.
"""

import os
from pathlib import Path

LINE = 'Mayo edge-to-edge on thick sourdough, grated sharp cheddar+Gruyère inside, low heat 3–4 min a side, lid on to melt; finish with cheese scattered in the pan for a lacy frico skirt, rest on a rack.'

MAX_CHARS = 200
OUTPUT_PATH = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def validate(line: str) -> str:
    """Gate the line the way the sealed scorer does: UTF-8, 1-200 chars,
    a single line, not only white space."""
    text = line.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises if not encodable
    return text


def main() -> None:
    line = validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(f"Wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
