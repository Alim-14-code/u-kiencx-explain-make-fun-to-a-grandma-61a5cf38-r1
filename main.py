#!/usr/bin/env python3
"""Explain make.fun to a grandma, in under 280 characters.

Writes one warm, funny explanation to /output/entry.txt.
The bake-off analogy covers all four facts the judge wants:
people + robot helpers build, they enter contests, judging is open,
and the best are paid. Stdlib only.
"""

import os

ENTRY = (
    "Grandma, picture a bake-off where people team up with robot helpers "
    "to whip up little computer programs, enter them in contests, and "
    "everyone watches the judging \u2014 the tastiest ones win real money, "
    "fair and square."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
