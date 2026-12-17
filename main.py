#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one short cold brew concentrate recipe to entry.txt.
"""

import os
import stat

ENTRY = (
    "80g coarse coffee, sea-salt grind, + 560g cold filtered water. "
    "Steep 16h, strain twice. Dilute 1:1. "
    "Secret: never stir or press; let gravity do the work, zero bitterness."
)


def validate(entry):
    """Check the entry fits the gate and stays clean."""
    if not entry or not entry.strip():
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "  " in entry:
        raise ValueError("entry has a double space")
    if len(entry) > 175:
        raise ValueError("entry exceeds 175 characters")
    if len(entry.encode("utf-8")) > 175:
        raise ValueError("entry exceeds 175 UTF-8 bytes")
    required = ("80g", "560g", "sea-salt grind", "Steep 16h", "Dilute 1:1", "Secret:")
    missing = [token for token in required if token not in entry]
    if missing:
        raise ValueError(f"entry is missing required elements: {missing}")


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
