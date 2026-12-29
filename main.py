#!/usr/bin/env python3
"""Grilled cheese entry: hand the harness one cookable line."""

import os
from pathlib import Path

SANDWICH_LINE = (
    "Mayo edge-to-edge on thick sourdough, grated sharp cheddar+Gruyère "
    "inside, low heat 3–4 min a side, lid on to melt; finish with cheese "
    "scattered in the pan for a lacy frico skirt, rest on a rack."
)
SANDWICH_CHAR_LIMIT = 200


def grilled_cheese_destination() -> Path:
    mayo_dir = os.getenv("OUTPUT_DIR") or os.getenv(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    return Path(mayo_dir).joinpath("entry.txt")


def plate_the_sandwich() -> None:
    if "\n" in SANDWICH_LINE or len(SANDWICH_LINE) > SANDWICH_CHAR_LIMIT:
        raise ValueError("sandwich line must fit on one short line")
    plate = grilled_cheese_destination()
    plate.parent.mkdir(parents=True, exist_ok=True)
    plate.write_text(SANDWICH_LINE + "\n", encoding="utf-8")
    print(f"grilled cheese: wrote {len(SANDWICH_LINE)} chars to {plate}")


if __name__ == "__main__":
    plate_the_sandwich()
