#!/usr/bin/env python3
"""Entry for One Pound, One Perfect Banana Cake (u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5).

Writes one line (max 200 characters) for the judge to /output/entry.txt:
the brief's ask, landed in a single read, grounded and specific. No network,
no randomness: every run writes the same text so both graded runs match
byte for byte.
"""
from pathlib import Path

LINE = """One pound of cake: 3 mashed bananas, 1 egg, 1 cup flour, half cup sugar, 35 minutes at 180C - the pound is optional if nobody weighs it."""


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    print(text, f"({len(text)} chars)")


if __name__ == "__main__":
    main()
