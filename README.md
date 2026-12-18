[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/tungviperls-rgb/cold-brew-concentrate/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/tungviperls-rgb/cold-brew-concentrate/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

# The 3-Minute Barista Cold Brew Concentrate Formula (v3)

Entry for the make.fun bounty:
https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f

## Winning entry (174 characters / 174 bytes, pure ASCII, one line)

> 90g coffee, raw-sugar grind, +720g water (1:8) +1g salt. Stir, lid, fridge 18h. Paper-filter, no squeeze. Makes ~540g; 90g+90g ice water. Keeps 7 days; salt kills bitterness.

Gate is 1–180 characters; the winner keeps a 6-character/byte margin.
It covers exact coffee and water grams, the 1:8 ratio, a concrete grind
cue (raw sugar), steep time and place (fridge, 18h), the filter step with
a no-squeeze rule, expected yield (~540g), an exact serving dilution
(90g concentrate + 90g ice water), storage life (7 days), and the pro
secret against bitterness: 1g of salt in the steep.

## How to run

```sh
python3 main.py
```

Writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is
set, otherwise to `/output/entry.txt`. The script validates the entry
(single line, ASCII, within the 180 character/byte gate) before writing,
writes atomically, and reads the file back to verify it before exiting.

## Internal variant competition

16 genuinely different variants competed, scored on ratio precision,
repeatability, flavor balance, and clarity, with both character and byte
counts checked by script against a self-imposed 175 limit (gate minus
margin). Angles tried: fridge vs room-temperature steep, 1:6 / 1:7 / 1:8
ratios, raw-sugar / breadcrumb / sea-salt / kosher-salt / coarse-sand grind
cues, cold bloom and rest steps, stir-at-1h, double filtering, salt as the
anti-bitterness secret, milk serving, big-ice serving, yield and storage
notes. Most first drafts landed at 178–188 characters and were eliminated
or trimmed; the finalists were then re-scored:

| Variant angle | Chars/bytes | Verdict |
| --- | ---: | --- |
| 90g/720g 1:8, fridge 18h, yield + serving + storage, "sweet, no bite" | 170 | Clear and repeatable, but the anti-bitterness secret (fridge + no squeeze) is the weakest part |
| 100g/700g 1:7 + 1g salt, fridge 18h, yield, 1:1, storage | 177 | Strong secret, over the 175 margin |
| 75g/600g 1:8 + 1g salt, fridge 18h, yield, serving, storage | 176 | Strong, still over margin |
| 90g/720g 1:8 + 1g salt, fridge 18h, yield, serving, storage, salt secret stated | 174 | **Winner** — keeps every precision/repeatability detail and names why the salt is there, inside the margin |

The full 16 first-round drafts (178–188 chars each) explored: 90g/720g
fridge with stir-10s; 100g/800g breadcrumb fridge 16h; 80g/640g 20C bloom
14h; 75g/600g + salt; 120g/720g 1:6 room-temp double-filter; 60g/480g
fridge 20h with milk serving; 85g/680g stir-at-1h; 90g/630g fridge 24h;
100g/700g + salt; 70g/560g cold bloom; 95g/760g rinsed paper; 80g/560g
big-ice serving; 110g/880g 10-minute filter; 65g/520g + 0.5g salt;
90g/720g with a 1h chilled rest; 88g/704g stir-once-only. Room-temperature
and bloom angles scored lower on flavor balance and repeatability than the
fridge steep; milk and big-ice servings scored lower on clarity than the
exact 90g+90g dilution; salt variants scored highest on flavor balance
because the secret is specific, measurable (1g), and explained.

## License

MIT — see `LICENSE`.
