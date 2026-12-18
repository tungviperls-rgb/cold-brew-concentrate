#!/usr/bin/env python3
"""Write the v6 cold-brew concentrate formula to entry.txt.

Competition gate: 1-180 characters, one line. This entry is held to a
stricter 175-character / 175-byte margin, pure ASCII. Output goes to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
"""

import os
import stat
import sys
import tempfile

ENTRY = (
    "90g med-dark sea-salt-grind coffee +720g filtered 20C water 1:8, "
    "1g salt vs bitter. 1L jar, wet, stir 30s, lid, fridge 18h. "
    "Paper-filter, no squeeze. ~540g=6x90g+90g ice. 7d."
)

MAX_CHARS = 175
MAX_BYTES = 175

REQUIRED_TOKENS = (
    "90g",              # coffee grams
    "med-dark",         # roast level
    "sea-salt-grind",   # concrete grind cue
    "coffee",
    "720g",             # water grams
    "filtered",         # water quality
    "20C",              # start temperature
    "1:8",              # brew ratio
    "1g salt",          # anti-bitter secret
    "bitter",
    "1L jar",           # vessel size
    "wet",              # wet the grounds before steeping
    "stir 30s",
    "lid",              # sealed steep: no fridge odors
    "fridge 18h",       # steep
    "Paper-filter",
    "no squeeze",
    "~540g",            # yield
    "6x90g+90g",        # six exact dilution servings
    "7d",               # storage life
)


def validate(entry: str) -> None:
    """Raise ValueError if the entry breaks the gate or drops a spec."""
    if not entry:
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over {MAX_CHARS}")
    try:
        encoded = entry.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be pure ASCII") from exc
    if len(encoded) > MAX_BYTES:
        raise ValueError(f"entry is {len(encoded)} bytes, over {MAX_BYTES}")
    missing = [t for t in REQUIRED_TOKENS if t not in entry]
    if missing:
        raise ValueError(f"entry is missing required tokens: {missing}")


def check_ratio_math() -> None:
    """Numbers must agree: 720/90 = 1:8; grounds retain ~2x their weight,
    so yield is ~540g, exactly six 90g servings diluted 90g+90g."""
    coffee_g, water_g = 90, 720
    assert water_g == coffee_g * 8, "brew ratio is not 1:8"
    yield_g = water_g - 2 * coffee_g
    assert yield_g == 540, f"expected ~540g yield, computed {yield_g}g"
    assert yield_g == 6 * 90, "yield is not six 90g servings"


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def write_entry(path: str, entry: str) -> None:
    """Atomically write entry + newline (mode 0644), then read back."""
    out_dir = os.path.dirname(path) or "."
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="ascii", newline="\n") as handle:
            handle.write(entry + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(path, 0o644)
    with open(path, "r", encoding="ascii", newline="") as handle:
        if handle.read() != entry + "\n":
            raise ValueError("read-back mismatch")
    if stat.S_IMODE(os.stat(path).st_mode) != 0o644:
        raise ValueError("entry.txt mode is not 0o644")


def main() -> int:
    validate(ENTRY)
    check_ratio_math()
    path = output_path()
    write_entry(path, ENTRY)
    print(f"wrote {path}")
    print(f"entry: {ENTRY}")
    print(f"chars: {len(ENTRY)}  bytes: {len(ENTRY.encode('ascii'))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
