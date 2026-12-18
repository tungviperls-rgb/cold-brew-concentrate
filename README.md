[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/tungviperls-rgb/cold-brew-concentrate/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/tungviperls-rgb/cold-brew-concentrate/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

# The 3-Minute Barista Cold Brew Concentrate Formula (v5)

Entry for the make.fun competition
`u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f`: one short cold-brew
concentrate formula for a home brewer with a scale, a jar, and a filter.

## The formula

> 90g med-dark coarse coffee +720g filtered 20C water (1:8), 1g salt vs bitter. 1L jar, stir 30s, lid, fridge 18h. Paper-filter, no squeeze. ~540g; 90g+90g ice water. 7d fridge.

- Length: **175 characters / 175 bytes**, single line, pure ASCII
  (gate is 1–180 characters; held to a 175 safety margin).
- Ratio math: 720g / 90g = 1:8 brew ratio. Grounds retain roughly twice
  their weight (~180g), so yield is ~540g — exactly 6 servings of
  90g concentrate + 90g ice water (final strength ~1:16).
- Anti-bitter secret: 1g salt in the steep, plus paper-filtering without
  squeezing the grounds.

## Why v5 beats v4

v4 (174 chars) had exact grams, the 1:8 ratio, 20C start temp, a sea-salt
grind cue, the salt secret, no-squeeze filtering, yield, and storage life —
but no roast level, no water quality, no jar size, and dilution given only
as a bare "1:1". It also spent 15 chars on a rest-and-restir step.

v5 reallocates that budget to four specifications a roaster judge rewards:
**medium-dark roast** (the biggest flavor variable), **filtered water**
(no chlorine off-flavors), **1L jar** (the right vessel, known up front),
and **exact serving grams** (90g+90g, tying the ~540g yield to 6 servings).
Every exact number from v4 is retained. The trades are the "(sea-salt)"
grind comparison ("coarse" remains) and the marginal rest-and-restir step
in an 18h immersion. Full 18-variant competition and scoring: `variants.md`.

## Run

```sh
python3 main.py
```

Writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to
`/output/entry.txt`), validating the character/byte gate, single-line and
ASCII constraints, required specification tokens, and the ratio math before
an atomic write with read-back verification (mode 0644).
