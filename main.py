#!/usr/bin/env python3
"""Write a one-line cold-brew concentrate recipe to entry.txt.

The recipe is designed for a home brewer with a scale, a jar, and a
paper filter. It favours repeatability: an exact 1:7 coffee-to-water
ratio, a stated water temperature, a measured pre-wet, a covered
steep, and a rinsed paper filter so no paper taste reaches the cup.
The anti-bitterness secret is to strain through that rinsed paper
and never press the grounds, which keeps harsh fines out.
"""

import os
import stat
import sys

RECIPE = (
    "85g coarse sea-salt coffee + 595g 20C filtered water (1:7). "
    "Wet 100g, rest 1 min, add rest. Steep 15h covered, "
    "rinsed-paper strain, never press. Dilute 1:1; sweet, zero bite."
)

MAX_LENGTH = 175
REQUIRED_TOKENS = (
    "85g",
    "595g",
    "coarse",
    "sea-salt",
    "20C",
    "1:7",
    "100g",
    "1 min",
    "15h",
    "rinsed-paper",
    "never press",
    "Dilute 1:1",
)


def validate(recipe):
    """Raise ValueError unless the recipe fits the entry gate."""
    if not recipe:
        raise ValueError("recipe is empty")
    if "\n" in recipe or "\r" in recipe:
        raise ValueError("recipe must be a single line")
    if "  " in recipe:
        raise ValueError("recipe must not contain double spaces")
    if recipe != recipe.strip():
        raise ValueError("recipe must not have surrounding whitespace")
    if len(recipe) > MAX_LENGTH:
        raise ValueError("recipe exceeds 175 characters")
    if len(recipe.encode("utf-8")) > MAX_LENGTH:
        raise ValueError("recipe exceeds 175 bytes")
    for token in REQUIRED_TOKENS:
        if token not in recipe:
            raise ValueError(f"recipe is missing required token: {token}")
    if not recipe.isascii():
        raise ValueError("recipe must be plain ASCII so chars equal bytes")
    if 85 * 7 != 595:
        raise ValueError("coffee-to-water ratio must be exactly 1:7")
    return recipe


def main():
    recipe = validate(RECIPE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(recipe)
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(recipe)
    return 0


if __name__ == "__main__":
    sys.exit(main())
