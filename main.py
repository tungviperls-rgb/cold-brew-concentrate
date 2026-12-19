#!/usr/bin/env python3
"""Write the v7 cold-brew concentrate formula to entry.txt.

Competition gate: 1-180 characters, one line. This entry is held to a
stricter 175-character / 175-byte margin, pure ASCII. Output goes to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.

v7 changes the spec itself, not just the wording: round 100g/800g
numbers, a medium roast, and a new anti-bitter secret (sift out the
bitter dust/fines before steeping) plus a rinsed paper filter.
"""

import os
import stat
import sys
import tempfile

ENTRY = (
    "100g medium sea-salt-grind coffee, sift bitter dust, "
    "+800g filtered 20C water 1:8. 1.5L jar, stir 30s, lid, "
    "fridge 18h. Rinse paper-filter, no press. "
    "~600g=6x100g+100g ice. 7d"
)

MAX_CHARS = 175
MAX_BYTES = 175

REQUIRED_TOKENS = (
    "100g",             # coffee grams (round dose)
    "medium",           # roast level: less inherent bitterness
    "sea-salt-grind",   # concrete grind cue
    "coffee",
    "sift bitter dust",  # pro secret: fines over-extract bitter
    "800g",             # water grams
    "filtered",         # water quality
    "20C",              # start temperature
    "1:8",              # brew ratio
    "1.5L jar",         # vessel sized for the batch, stir headroom
    "stir 30s",
    "lid",              # sealed steep: no fridge odors
    "fridge 18h",       # steep
    "Rinse paper-filter",  # no paper taste in the cup
    "no press",         # gravity only: pressing squeezes out bitter
    "~600g",            # yield
    "6x100g+100g",      # six exact dilution servings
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
    """Numbers must agree: 800/100 = 1:8; grounds retain ~2x their
    weight, so yield is ~600g, exactly six 100g servings. Each serving
    diluted with an equal 100g of ice lands at a nominal 1:16 final
    strength (half the 1:8 concentrate) as the ice melts."""
    coffee_g, water_g = 100, 800
    assert water_g == coffee_g * 8, "brew ratio is not 1:8"
    yield_g = water_g - 2 * coffee_g
    assert yield_g == 600, f"expected ~600g yield, computed {yield_g}g"
    assert yield_g == 6 * 100, "yield is not six 100g servings"
    serving_g, ice_g = 100, 100
    assert serving_g + ice_g == 2 * serving_g, "dilution is not 1:1"
    final_ratio = 8 * (serving_g + ice_g) // serving_g
    assert final_ratio == 16, f"final strength is 1:{final_ratio}, not 1:16"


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
