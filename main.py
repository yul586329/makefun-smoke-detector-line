#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty: Smoke Detector Restaurant Review."""

import os
from pathlib import Path

ENTRY = 'Tasting notes: ash, panic, and a smoke alarm solo. The chef calls it blackened; the fire department calls it Tuesday.'
LIMIT = 180


def validate(entry):
    if not entry or entry.strip() != entry:
        raise ValueError("entry must be non-empty without surrounding whitespace")
    if len(entry) > LIMIT:
        raise ValueError("entry exceeds the character limit")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")


def main():
    validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
