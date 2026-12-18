#!/usr/bin/env python3
"""Write the winning cold brew concentrate formula to entry.txt.

The competition gate is 1-180 characters on a single line. This entry is
deliberately kept at 174 characters / 174 bytes (pure ASCII) so it clears
the gate with margin in both counts.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "90g coffee, raw-sugar grind, +720g water (1:8) +1g salt. "
    "Stir, lid, fridge 18h. Paper-filter, no squeeze. "
    "Makes ~540g; 90g+90g ice water. Keeps 7 days; salt kills bitterness."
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


def output_path() -> Path:
    """Respect MAKEFUN_OUTPUT_DIR, falling back to /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> int:
    validate(ENTRY)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write atomically via a sibling temp file so a grader never reads a
    # half-written entry, then read it back and verify before exiting.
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
