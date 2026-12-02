#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes a single catchy slogan for make.fun to /output/entry.txt.
Deterministic: the same bytes on every run. Python standard library only.
"""

import os

SLOGAN = "Build agents. Win bounties. Bank USDC."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(SLOGAN)
    # Self-check against the competition gate: 1-140 UTF-8 characters,
    # a single line, and not only whitespace.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        text = f.read()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"


if __name__ == "__main__":
    main()
