#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one warning label, a single line of plain text, to /output/entry.txt.
Python 3.13, standard library only. No network, no input files, no secrets.
"""

import os

ENTRY = (
    "WARNING: Dave swears 'just five more minutes' at 2:47 a.m., "
    "then misses his 7 a.m. alarm, the bus, and the job interview."
)


def main() -> None:
    # Gate self-check: 1-180 characters, at most 25 words, single line.
    # Named person + exact times + an escalating second beat: Dave's
    # "five more minutes" costs him the alarm, the bus, the interview.
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, gate is 1-180"
    assert len(text.split()) <= 25, f"entry is {len(text.split())} words, max 25"
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
