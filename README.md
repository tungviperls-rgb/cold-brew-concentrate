[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/tungviperls-rgb/cold-brew-concentrate/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/tungviperls-rgb/cold-brew-concentrate/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

# The 3-Minute Barista Cold Brew Concentrate Formula (v4)

90g coarse (sea-salt) coffee +720g 20C water (1:8), 1g anti-bitter salt. Stir 30s, rest 10m, stir, lid, fridge 18h. Paper-filter, no squeeze. ~540g; 1:1 ice water. Fridge 7d.

174 characters / 174 bytes, pure ASCII, one line (gate: 1–180).

## Why v4 beats v3

Same length and same exact backbone (90g : 720g = 1:8, 18h fridge steep,
paper-filter with no squeeze, ~540g yield, 7-day life), but v4 adds the
repeatability details v3 missed: a 20C water temperature, a timed
stir–rest 10m–stir wetting sequence so no grounds stay dry, a clearer
"coarse (sea-salt)" grind cue, the anti-bitter purpose stated with the
salt, explicit fridge storage, and a scalable 1:1 serving ratio instead
of one fixed glass size. Sixteen variants competed internally; see
`variants.md`.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (or `/output`), validates the
gate in both characters and bytes, reads the file back to verify, and
prints the counts. Standard library only.
