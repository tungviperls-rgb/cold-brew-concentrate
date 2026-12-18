# Cold brew concentrate v5 — internal variant competition

Competition: `u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f`
Gate: 1–180 characters, single line. Safety margin used here: **≤175 chars and ≤175 bytes**, pure ASCII.
Judge lens (pairwise, roaster): ratio precision, repeatability, flavor balance, crystal-clear steps.
Scoring: P = precision, R = repeatability, F = flavor balance, C = clarity, each /5, total /20.
Variants over 175 are marked ineligible under the safety margin even if under the 180 gate.

## Incumbent v4 (174 chars / 174 bytes) — P4 R4 F4 C4 = 16/20

> 90g coarse (sea-salt) coffee +720g 20C water (1:8), 1g anti-bitter salt. Stir 30s, rest 10m, stir, lid, fridge 18h. Paper-filter, no squeeze. ~540g; 1:1 ice water. Fridge 7d.

Strengths: exact grams, explicit 1:8, start-temp, sea-salt grind cue, salt secret, no-squeeze, yield, storage.
Gaps: no roast level, water quality unspecified, no jar size, dilution only as a ratio (no serving grams),
and 15 chars spent on a rest-and-restir step whose benefit in an 18h immersion is marginal.

## Variants (18)

### V1 — 175 chars / 175 bytes — P5 R5 F5 C4 = 19/20 — WINNER
90g med-dark coarse coffee +720g filtered 20C water (1:8), 1g salt vs bitter. 1L jar, stir 30s, lid, fridge 18h. Paper-filter, no squeeze. ~540g; 90g+90g ice water. 7d fridge.

### V2 — 172 chars / 172 bytes — P4 R5 F5 C4 = 18/20
90g med-dark coarse coffee +720g filtered water, 1g salt vs bitter. 1L jar: wet 180g, stir 30s, top up, lid, 4C 18h. Paper-filter, no squeeze. ~540g; 90g+90g ice water. 7d.
Wet-stage precision and 4C steep are excellent, but it drops the explicit 1:8 ratio and the 20C start temp,
and "7d" alone does not say where to store it. Loses pairwise on ratio precision vs V1/v4.

### V3 — 181 chars / 181 bytes — ineligible (over gate) — P5 R5 F5 C4 = 19/20 raw
100g med-dark coarse coffee +800g filtered water (1:8), 1g salt vs bitter. 1L jar: wet 200g, stir 30s, top up, lid, 4C 18h. Paper-filter, no squeeze. ~600g; 100g+100g ice water. 7d.
Roundest numbers, but 100g+800g nearly fills a 1L jar before stirring, and it busts the gate.

### V4 — 177 chars / 177 bytes — ineligible (over margin) — P5 R4 F4 C4 = 17/20
90g med-dark coarse coffee +630g filtered 20C water (1:7), 1g salt vs bitter. Stir 30s, lid, room temp 12h. Paper-filter, no squeeze. ~450g; serve 75g+105g ice water. Fridge 7d.
1:7 room-temp is faster and stronger, but room temp is the least repeatable variable and 75+105 serving math is fussy.

### V5 — 174 chars / 174 bytes — P4 R4 F3 C4 = 15/20
80g med-dark coarse coffee +800g filtered water (1:10), 1g salt vs bitter. 1L jar, stir 30s, lid, fridge 16h. Paper-filter, no squeeze. ~640g; serve 160g over ice. Fridge 5d.
1:10 is barely a concentrate; "over ice" dilution depends on melt, and 5d storage is a downgrade.

### V6 — 182 chars / 182 bytes — ineligible (over gate) — P5 R4 F5 C3 = 17/20
90g med-dark coffee, 1000um grind +720g filtered 20C water (1:8), 1g salt vs bitter. 1L jar, stir 30s, lid, fridge 18h. Paper-filter, no squeeze. ~540g; 90g+90g ice water. 7d fridge.
Microns are precise for a roaster but a home brewer cannot verify 1000um; sea-salt/coarse is the usable cue.

### V7 — 186 chars / 186 bytes — ineligible (over gate) — P4 R5 F4 C4 = 17/20
90g med-dark coarse coffee +720g filtered 20C water (1:8). 1L jar, stir 30s, lid, fridge 18h. Paper-filter; never squeeze grounds, the bitter secret. ~540g; 90g+90g ice water. 7d fridge.
No-squeeze as the sole secret is weaker than salt + no-squeeze combined.

### V8 — 181 chars / 181 bytes — ineligible (over gate) — P5 R5 F5 C4 = 19/20 raw
90g med-dark coarse coffee +720g filtered water (1:8), 0.5g salt blocks bitterness. 1L jar, stir 30s, lid, fridge 18h. Paper-filter, no squeeze. ~540g; 90g+90g ice water. 7d fridge.
Mechanism wording is nice, but it busts the gate and drops the 20C start temp to do it.

### V9 — 187 chars / 187 bytes — ineligible (over gate) — P5 R5 F5 C3 = 18/20
90g med-dark coarse (sea-salt) coffee +720g filtered water (1:8), 1g salt vs bitter. Wet 180g, rest 10m, top up, stir, lid, fridge 18h. Paper-filter, no squeeze. ~540g; 90g+90g ice water.
Everything-at-once version; proves roast+filtered+sea-salt+wet+rest cannot all fit, and storage life fell out.

### V10 — 180 chars / 180 bytes — ineligible (over margin) — P4 R5 F5 C5 = 19/20 raw
3-min active: 90g med-dark coarse coffee +720g filtered water (1:8), 1g salt vs bitter. Stir 30s in 1L jar, lid, fridge 18h. Paper-filter, no squeeze. ~540g; 90g+90g ice water. 7d.
Title-matching hook is attractive, but it spends 14 chars to say what the steps already imply and loses 20C.

### V11 — 178 chars / 178 bytes — ineligible (over margin) — P4 R5 F3 C4 = 16/20
90g dark-roast coarse coffee +720g filtered water (1:8), 1g salt vs bitter. 1L jar, stir 30s, lid, fridge 14h only. Paper-filter, no squeeze. ~540g; 90g+90g ice water. 7d fridge.
Dark roast at 1:8 trends ashy/bitter; medium-dark is the balanced cold-brew roast.

### V12 — 181 chars / 181 bytes — ineligible (over gate) — P4 R3 F4 C4 = 15/20
90g light-med coarse coffee +720g filtered 20C water (1:8), 1g salt vs bitter. Stir 30s, lid, room temp 14h for floral notes. Paper-filter, no squeeze. ~540g; 90g+90g ice water. 5d.
Floral light roast is a niche pick; room-temp repeatability and 5d storage lose to the fridge method.

### V13 — 180 chars / 180 bytes — ineligible (over margin) — P5 R5 F5 C4 = 19/20 raw
75g med-dark coarse coffee +600g filtered water (1:8), 1g salt vs bitter. 750ml jar, stir 30s, lid, fridge 18h. Paper-filter, no squeeze. ~450g; serve 75g+75g ice water. Fridge 7d.
Clean small batch, but no better than V1 and 5 chars over the safety margin.

### V14 — 171 chars / 171 bytes — P4 R4 F4 C4 = 16/20
90g med-dark coarse coffee +720g filtered water (1:8), 1g salt vs bitter. 1L jar, stir 30s, lid, fridge 18h. Paper-filter, no squeeze. ~540g; 120g over 60g ice. Fridge 7d.
120g over 60g ice is a 2:1 pour whose final strength depends on melt rate; V1's 90+90 ice water is exact.

### V15 — 184 chars / 184 bytes — ineligible (over gate) — P4 R5 F4 C3 = 16/20
90g med-dark coarse coffee +720g filtered water (1:8), 1g salt vs bitter. 1L jar, stir 30s, lid, fridge 18h. Paper-filter twice, no squeeze, for clarity. ~540g; 90g+90g ice water. 10d.
Double-filtering and a 10d claim overpromise; flavor fades well before day 10.

### V16 — 178 chars / 178 bytes — ineligible (over margin) — P5 R4 F5 C4 = 18/20
90g med-dark coarse (sea-salt) coffee +720g filtered 20C water (1:8), 1g salt vs bitter. Stir 30s, lid, fridge 18h. Paper-filter, no squeeze. ~540g; 90g+90g ice water. 7d fridge.
Keeps sea-salt but loses the jar size; 3 chars over margin. This is the direct proof that
sea-salt cue + jar + roast + filtered cannot all fit — V1 trades the cue, keeps the jar.

### V17 — 180 chars / 180 bytes — ineligible (over margin) — P4 R5 F4 C4 = 17/20
90g med-dark coarse coffee +720g spring water (1:8), 1g salt vs bitter. 1L jar: wet 180g, stir 30s, top up, lid, fridge 18h. Paper-filter, no squeeze. ~540g; 90g+90g ice water. 7d.
"Spring water" mineral content varies by brand; "filtered" is the repeatable instruction.

### V18 — 187 chars / 187 bytes — ineligible (over gate) — P5 R5 F4 C3 = 17/20
85g med-dark coarse coffee +680g filtered water (1:8), 1g salt vs bitter. 1L jar, stir 30s, rest 10m, stir, lid, fridge 16h. Paper-filter, no squeeze. ~510g; 85g+85g ice water. 7d fridge.
Keeping v4's rest-and-restir on top of the new specs busts the gate; the rest step is the right cut.

## Winner vs v4, point by point

Winner (V1, 175/175):
> 90g med-dark coarse coffee +720g filtered 20C water (1:8), 1g salt vs bitter. 1L jar, stir 30s, lid, fridge 18h. Paper-filter, no squeeze. ~540g; 90g+90g ice water. 7d fridge.

Gains over v4:
1. **Roast level** — "med-dark" added. Roast is the single biggest flavor variable v4 left unspecified;
   medium-dark gives chocolate/caramel sweetness with low acidity in cold extraction.
2. **Water quality** — "filtered" added. Removes chlorine/chloramine off-flavors; a roaster judge
   treats unfiltered tap water as a repeatability hole.
3. **Jar size** — "1L jar" added. 90g coffee + 720g water needs headroom to stir; the brewer
   now knows the vessel before starting, not after overflow.
4. **Exact serving grams** — "90g+90g ice water" replaces v4's bare "1:1 ice water". Same dilution,
   but now it is a weighable serving (180g drink) and it ties to the ~540g yield: exactly 6 servings.
5. **Storage wording kept and tightened** — "7d fridge" retains v4's shelf life in fewer chars.

Kept from v4 (load-bearing): 90g/720g exact grams, explicit (1:8), 20C start temp, 1g salt
anti-bitter secret, stir 30s, lid, fridge 18h, paper-filter, no squeeze, ~540g yield, 7d storage.
Ratio math checks: 720/90 = 8 (1:8); grounds retain roughly 2x their weight (~180g), so
720 − 180 ≈ 540g yield; 540/90 = 6 servings of 90g concentrate + 90g ice water (final ~1:16).

Deliberate trades (what v5 gives up, and why it is worth it):
- "(sea-salt)" grind comparison dropped; "coarse" alone remains. V16 proves keeping both the cue
  and the new specs exceeds the margin. "Coarse" is the standard cold-brew grind instruction and
  the least load-bearing of the competing details.
- "rest 10m, stir" double-stir dropped. In an 18h fridge immersion, a single thorough 30s stir
  saturates the grounds; the rest step bought little extraction and cost 15 chars — exactly the
  budget that pays for roast + filtered + jar + serving grams.

Net: four judge-relevant specifications added, two low-value details removed, every exact number
from v4 retained, 175 chars / 175 bytes (5 under the 180 gate). This is a genuine improvement,
not a reshuffle.
