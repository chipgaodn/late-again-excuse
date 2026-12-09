#!/usr/bin/env python3
"""Write one line: the funniest single excuse for arriving late.

Deterministic: the same bytes on every run, no input, no randomness,
no network, no environment dependence.

The entry is validated before it is written: it must be a single
sentence of 1-140 characters (the competition gate), so a broken line
can never reach the output file.
"""

import os

LINE = "Sorry I'm late \u2014 I got stuck behind a hearse and overtaking the dead felt rude."


def validate(line):
    """Check the entry against the competition gate before writing it."""
    text = line.strip()
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text == line, "entry must have no leading or trailing space"
    assert "\n" not in line, "entry must be a single line"
    assert line.count(".") == 1 and line.endswith("."), (
        "entry must be exactly one sentence"
    )
    return text


def main():
    entry = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
