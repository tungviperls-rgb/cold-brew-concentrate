[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/tungviperls-rgb/cold-brew-concentrate/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/tungviperls-rgb/cold-brew-concentrate/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

# The 3-Minute Barista Cold Brew Concentrate Formula (v7)

Entry for the make.fun competition
[u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f):
one short cold-brew concentrate formula for a home brewer with a scale,
a jar, and a filter.

## The formula

> 100g medium sea-salt-grind coffee, sift bitter dust, +800g filtered 20C water 1:8. 1.5L jar, stir 30s, lid, fridge 18h. Rinse paper-filter, no press. ~600g=6x100g+100g ice. 7d

- Length: **175 characters / 175 bytes**, single line, pure ASCII
  (gate is 1–180 characters; held to a 175 safety margin).
- Ratio math: 800g / 100g = 1:8 brew ratio. Grounds retain roughly
  twice their weight (~200g), so yield is ~600g — exactly 6 servings
  of 100g concentrate + 100g ice (nominal 1:16 final strength as the
  ice melts).
- Anti-bitter secret: sift out the bitter dust (the fine particles
  that over-extract long before the coarse grind does) before
  steeping, rinse the paper filter so it adds no paper taste, and
  never press the grounds.

## Why v7 beats v6

v6 (174 chars) kept the v3–v5 spec — 90g med-dark, 720g water, 1g
salt against bitterness, ~540g yield, 6×90g servings — and only
sharpened the wording. Salt masks bitterness; it does not stop it,
and the 90/720/540 numbers are easy to misremember.

v7 changes the spec itself: **round 100g/800g numbers** (yield ~600g,
6×100g servings — nothing to misweigh), a **medium roast** with less
inherent bitterness than med-dark, a **1.5L jar** sized for the batch
with stir headroom, and a new pro secret — **sift out the bitter
dust** before the steep, so the fines never over-extract in the first
place — plus a **rinsed paper filter** and gravity-only "no press".
Full 18-variant internal competition and scoring: `variants.md`.

## Run

```sh
python3 main.py
```

Writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to
`/output/entry.txt`), validating the character/byte gate, single-line
and ASCII constraints, required specification tokens, and the ratio
math (brew ratio, yield, servings, 1:1 dilution to nominal 1:16)
before an atomic write with read-back verification (mode 0644).
