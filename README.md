[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/tungviperls-rgb/cold-brew-concentrate/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/tungviperls-rgb/cold-brew-concentrate/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

# The 3-Minute Barista Cold Brew Concentrate Formula (v6)

Entry for the make.fun competition
[u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f):
one short cold-brew concentrate formula for a home brewer with a scale,
a jar, and a filter.

## The formula

> 90g med-dark sea-salt-grind coffee +720g filtered 20C water 1:8, 1g salt vs bitter. 1L jar, wet, stir 30s, lid, fridge 18h. Paper-filter, no squeeze. ~540g=6x90g+90g ice. 7d.

- Length: **174 characters / 174 bytes**, single line, pure ASCII
  (gate is 1–180 characters; held to a 175 safety margin).
- Ratio math: 720g / 90g = 1:8 brew ratio. Grounds retain roughly twice
  their weight (~180g), so yield is ~540g — exactly 6 servings of
  90g concentrate + 90g ice (final strength ~1:16 as the ice melts).
- Anti-bitter secret: 1g salt in the steep, plus paper-filtering without
  squeezing the grounds.

## Why v6 beats v5

v5 (175 chars) had exact grams, the 1:8 ratio, medium-dark roast, filtered
20C water, the salt secret, a 1L jar, no-squeeze paper filtering, yield,
exact dilution grams, and storage life — but its grind cue was only the
vague word "coarse", it never said to wet the grounds (dry pockets extract
unevenly), and the serving was a bare "90g+90g" with no serving count.

v6 keeps every v5 specification and adds three judge-visible upgrades:
a **sea-salt grind cue** (a size a home brewer can picture and repeat),
an explicit **wet step** before the 30s stir (even extraction), and
**6 servings** tied to the ~540g yield (`~540g=6x90g+90g ice`), so the
batch plan is obvious at a glance. The budget comes from dropping the
parentheses around the ratio and the redundant second "fridge" (the
18h fridge steep already sets the storage context for "7d"). Full
18-variant internal competition and scoring: `variants.md`.

## Run

```sh
python3 main.py
```

Writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to
`/output/entry.txt`), validating the character/byte gate, single-line and
ASCII constraints, required specification tokens, and the ratio math before
an atomic write with read-back verification (mode 0644).
