[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/tungviperls-rgb/cold-brew-concentrate/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/tungviperls-rgb/cold-brew-concentrate/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

# The 3-Minute Barista Cold Brew Concentrate Formula

A tiny program that writes one precise, repeatable cold-brew
concentrate recipe to `entry.txt`.

## Why this formula

- Exact 1:7 ratio: 85g coffee to 595g filtered water.
- Water temperature stated (20C) for repeatability.
- A measured 100g pre-wet and 1-minute rest wet every ground evenly.
- A covered 15-hour steep keeps the brew clean and consistent.
- Straining through rinsed paper removes paper taste.
- Never pressing the grounds keeps harsh fines and bitterness out.
- Dilute the concentrate 1:1 for a sweet cup with zero bite.

## Run it

```sh
python3 main.py
```

By default the recipe is written to `/output/entry.txt`.
Set `MAKEFUN_OUTPUT_DIR` to write it somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Output

One single line, at most 175 characters and 175 bytes,
written with mode 0644. The program validates the line
(single line, no double spaces, required tokens present)
before writing it.

## License

MIT. See `LICENSE`.
