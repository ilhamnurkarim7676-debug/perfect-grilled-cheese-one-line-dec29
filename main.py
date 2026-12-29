#!/usr/bin/env python3
"""Sourdough grilled-cheese one-liner with a frico finish.

Mayo outside, grated cheese inside, low heat under a lid: the sentence
below is the entire entry and this script simply parks it in entry.txt.
"""

import os
from pathlib import Path

MELT_SENTENCE = "Mayo edge-to-edge on thick sourdough, grated sharp cheddar+Gruyère inside, low heat 3–4 min a side, lid on to melt; finish with cheese scattered in the pan for a lacy frico skirt, rest on a rack."
SANDWICH_BUDGET = 200


class FricoEntry:
    """A tiny wrapper that knows where its one line belongs."""

    def __init__(self, sentence: str, budget: int) -> None:
        self.sentence = sentence
        self.budget = budget

    def destination(self) -> Path:
        folder_name = os.getenv("OUTPUT_DIR") or os.getenv(
            "MAKEFUN_OUTPUT_DIR", "/output"
        )
        return Path(folder_name).joinpath("entry.txt")

    def guard_against_overflow(self) -> None:
        if "\n" in self.sentence:
            raise ValueError("grilled-cheese sentence must stay on one line")
        if len(self.sentence) > self.budget:
            raise ValueError("grilled-cheese sentence exceeds its budget")

    def rest_on_rack(self) -> Path:
        self.guard_against_overflow()
        rack_path = self.destination()
        rack_path.parent.mkdir(parents=True, exist_ok=True)
        rack_path.write_text(self.sentence + "\n", encoding="utf-8")
        print(f"grilled cheese resting: {len(self.sentence)} chars at {rack_path}")
        return rack_path


if __name__ == "__main__":
    FricoEntry(MELT_SENTENCE, SANDWICH_BUDGET).rest_on_rack()
