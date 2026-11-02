---
title: Value structure - fighter versus background
tags: [maps, readability, value, lighting, review, research, track-n]
date: 2026-10-25
---
# Value structure: fighter versus background

## Purpose
Give map reviews a measurable way to check that heroes in any costume, from Batman's black to Superman's bright blue, red and white, stay separated from the environment behind them. "Looks fine to me" isn't evidence.

## Mechanism (own words)
**What the sources say**
- Smash keeps background colours toned down and keeps fighters readable at any camera distance.
- Valorant keeps material values close and interiors not too dark.
- The Level Design Book's darkness page puts characters as darker silhouettes against a brighter horizon at night.
- The Batcave brief already sets a luma table (Rec.709 luma averaged over a 9×9-pixel box) per element.

**The method**
- Value (lightness) is what makes a silhouette read. Hue matters less, which is why colour-blind players and small mobile screens depend on value.
- A fighter reads when the local background behind them differs in luma by enough **in one direction**: a dark figure on a lighter floor, or a light figure on a darker wall.
- The danger cases are mid-value costumes on mid-value backgrounds, and very dark costumes in dark alleys.

## Application to Smash Universe
**Background bands by map key (proposal):**

| Map key | Floor (behind the fighter at gameplay camera) | Walls up to 12 studs | Far band (backdrop) | Brightest allowed non-hero element |
|---|---|---|---|---|
| Light (Metropolis, Themyscira, Watchtower interior) | 100 to 170 | 110 to 190 | 150 to 210, lower contrast | 220 (ad screens, sun glints) |
| Mid (Kahndaq dusk) | 90 to 140 | 110 to 170 | 140 to 190 haze | 210 (fire cores) |
| Dark (Gotham, Batcave) | 30 to 60 in pockets | 15 to 40 | 25 to 50 haze, above the silhouettes | 200 to 235 small cores only |

**Contrast test (proposal):**
1. Place three R6 dummies in each pocket: black suit (luma ~20 to 40), mid suit (red or blue, ~80 to 110), white or gold suit (~180 to 220).
2. From the gameplay camera, sample the dummy torso box and the background box beside it.
3. **Pass:** |ΔL| ≥ 30 for at least two of the three dummies in every pocket, and ≥ 20 for the third.
4. **Fix on the map side:** adjust floor value, add a floor pool of light or rim fill, or calm a busy backdrop. **Never** add glow to characters (owner rule, Gotham).

**Saturation rule:** the background's average saturation in the fight band should stay below the typical hero costume saturation. Keep strong reds and blues off large surfaces near the fight (they're Superman's and Spider-Man's colours).

**VFX headroom:** ability VFX need the top of the value range. If a map already sits near 220 in the fight band, bright effects have nowhere to go, and you get the owner's "blinding white" complaint.

## Failure checklist
- [ ] A dummy test never run on a new map.
- [ ] Night pockets where black costumes fail (ΔL < 20).
- [ ] A white marble or white panel floor where white costumes fail.
- [ ] Large saturated red or blue surfaces in fight zones.
- [ ] Background highlights above 220 at fighter height.
- [ ] Fixes made by brightening characters.

## Sources (what was read)
- Source Gaming, [Melee stage design](https://sourcegaming.info/2017/07/22/melee_stage_design/) and the Nintendo Everything [CEDEC 2019 report](https://nintendoeverything.com/super-smash-bros-ultimate-devs-on-the-art-and-graphical-style-keeping-the-file-size-low-more/). Leads.
- Riot, [The Art of VALORANT Map Environments](https://playvalorant.com/en-us/news/dev/the-art-of-valorant-map-environments/).
- The Level Design Book, [Lighting for darkness](https://book.leveldesignbook.com/process/lighting/darkness).
- Vault: [Batcave lighting brief](../../SMASH%20Maps/Batcave/07%20Lighting,%20atmosphere,%20colour%20script%20and%20audio.md) (luma table method), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), track E [Three levels of readability on R6](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/04%20Three%20levels%20of%20readability%20on%20R6.md).

## Evidence limits
- The thresholds (ΔL 30/20) are proposals. They haven't been validated against player perception.
- Screenshot luma depends on graphics quality, so test at the quality level players use.

## Next exercise
Write a tiny offline Python script (Pillow) that takes a screenshot and two box coordinates and prints Rec.709 luma and ΔL. Run it on existing map screenshots.

Related: [19 Floor readability](19%20Floor%20readability%20under%20a%20looking-down%20camera.md) · [35 Night lighting that stays readable](35%20Night%20lighting%20that%20stays%20readable.md) · [70 Map review checklist](70%20Map%20review%20checklist.md) · [INDEX](INDEX.md)
