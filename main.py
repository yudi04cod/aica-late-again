#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes a single line (under 160 characters) to /output/entry.txt.
Deterministic: the same bytes on every run. No randomness, no
network, no secrets, no input files.
"""

import os

# The entry: one line, a straight-faced excuse a person might
# actually give a boss, built on a premise the rest of the field
# is unlikely to use (not the alarm, the traffic, or the dog).
ENTRY = "I got stuck behind a hearse and it felt rude to overtake."


def check_entry(text: str) -> None:
    """Fail loudly if the line would fail the sealed gate scorer."""
    if not 1 <= len(text) <= 159:
        raise ValueError(f"entry must be 1-159 characters, got {len(text)}")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    check_entry(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
