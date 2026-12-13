#!/usr/bin/env python3
"""Fridge light one-liner: the light narrates a 3 a.m. frosting theft."""

import os

LINE = (
    "3 a.m.: I lit him licking frosting off Maya's birthday cake, "
    "whispering 'just fixing the smudge'; he'll blame Maya at "
    "breakfast — her name's missing its Y."
)


def main() -> None:
    # Gate guard: one line, 1-160 characters, never only whitespace.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate is 160"
    assert "\n" not in LINE and LINE.strip(), "line must be a single line"
    out = os.environ.get("OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
