#!/usr/bin/env python3
"""Write the v5 cold-brew concentrate formula to entry.txt.

The competition gate is 1-180 characters on a single line; this entry is
held to a stricter 175-character / 175-byte safety margin, pure ASCII.
Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output.
"""

import os
import stat
import sys
import tempfile

ENTRY = (
    "90g med-dark coarse coffee +720g filtered 20C water (1:8), "
    "1g salt vs bitter. 1L jar, stir 30s, lid, fridge 18h. "
    "Paper-filter, no squeeze. ~540g; 90g+90g ice water. 7d fridge."
)

MAX_CHARS = 175
MAX_BYTES = 175

REQUIRED_TOKENS = (
    "90g",          # coffee grams
    "med-dark",     # roast level
    "coarse",       # grind cue
    "coffee",
    "720g",         # water grams
    "filtered",     # water quality
    "20C",          # start temperature
    "(1:8)",        # brew ratio
    "1g salt",      # anti-bitter secret
    "bitter",
    "1L jar",       # vessel size
    "stir 30s",
    "fridge 18h",   # steep
    "Paper-filter",
    "no squeeze",
    "~540g",        # yield
    "90g+90g",      # exact dilution serving
    "7d fridge",    # storage life
)


def validate(entry: str) -> None:
    """Raise ValueError if the entry breaks the gate or drops a spec."""
    if not entry:
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry has leading/trailing whitespace")
    chars = len(entry)
    if chars > MAX_CHARS:
        raise ValueError(f"entry is {chars} chars, over the {MAX_CHARS} margin")
    try:
        encoded = entry.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be pure ASCII") from exc
    if len(encoded) > MAX_BYTES:
        raise ValueError(f"entry is {len(encoded)} bytes, over the {MAX_BYTES} margin")
    missing = [token for token in REQUIRED_TOKENS if token not in entry]
    if missing:
        raise ValueError(f"entry is missing required tokens: {missing}")


def check_ratio_math() -> None:
    """Verify the formula's numbers agree with each other.

    90g coffee to 720g water must be the stated 1:8; grounds retain about
    twice their weight, so the ~540g yield must follow; and the yield must
    split into whole 90g servings for the 90g+90g dilution.
    """
    coffee_g, water_g = 90, 720
    if water_g != coffee_g * 8:
        raise ValueError("brew ratio is not 1:8")
    yield_g = water_g - 2 * coffee_g
    if yield_g != 540:
        raise ValueError(f"expected ~540g yield, computed {yield_g}g")
    if yield_g % 90 != 0:
        raise ValueError("yield does not split into whole 90g servings")


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def write_entry(path: str, entry: str) -> None:
    """Atomically write entry + newline to path with mode 0644, then verify."""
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
        read_back = handle.read()
    if read_back != entry + "\n":
        raise ValueError(f"read-back mismatch: {read_back!r} != {entry!r}")
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        raise ValueError(f"entry.txt mode is {oct(mode)}, expected 0o644")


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
