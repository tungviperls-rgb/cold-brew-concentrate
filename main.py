#!/usr/bin/env python3
"""Write the v4 cold brew concentrate formula to entry.txt.

Competition gate: 1-180 characters on a single line. The v4 entry is
174 characters / 174 bytes (pure ASCII), clearing the gate with margin
in both counts while adding water temperature, a timed wetting rest,
and explicit fridge storage over the v3 incumbent.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "90g coarse (sea-salt) coffee +720g 20C water (1:8), 1g anti-bitter salt. "
    "Stir 30s, rest 10m, stir, lid, fridge 18h. Paper-filter, no squeeze. "
    "~540g; 1:1 ice water. Fridge 7d."
)

MAX_CHARS = 180
MAX_BYTES = 180


def validate(entry: str) -> None:
    """Fail loudly if the entry would break the competition gate."""
    if not entry:
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    try:
        encoded = entry.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be plain ASCII") from exc
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, gate is {MAX_CHARS}")
    if len(encoded) > MAX_BYTES:
        raise ValueError(f"entry is {len(encoded)} bytes, gate is {MAX_BYTES}")
    # Guard the safety margin and the recipe's load-bearing numbers: a
    # future edit that drops the ratio, temperature, rest, or dilution,
    # or creeps past 175, should fail here instead of at the gate.
    if len(entry) > 175 or len(encoded) > 175:
        raise ValueError("entry exceeds the 175 char/byte safety margin")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry has leading/trailing or double spaces")
    for token in ("90g", "720g", "20C", "1:8", "rest 10m", "18h", "1:1"):
        if token not in entry:
            raise ValueError(f"entry is missing required detail: {token}")


def output_path() -> Path:
    """Respect MAKEFUN_OUTPUT_DIR, falling back to /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> int:
    validate(ENTRY)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Atomic write via a sibling temp file, then read back and verify,
    # so a grader never sees a half-written or corrupted entry.
    tmp = target.with_suffix(".txt.tmp")
    tmp.write_text(ENTRY + "\n", encoding="ascii")
    tmp.chmod(0o644)
    os.replace(tmp, target)
    written = target.read_text(encoding="ascii")
    if written != ENTRY + "\n":
        raise RuntimeError(f"read-back mismatch in {target}: {written!r}")
    validate(written.rstrip("\n"))
    print(f"wrote {target} ({len(ENTRY)} chars, {len(ENTRY.encode('ascii'))} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
