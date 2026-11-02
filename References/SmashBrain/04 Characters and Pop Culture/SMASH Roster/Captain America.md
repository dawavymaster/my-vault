---
title: "Captain America"
tags: [hero, marvel]
aliases: [CaptainAmerica]
---
# Captain America

## Identity
- Franchise: Marvel
- Internal id: `CaptainAmerica`
- In-game display name: Captain America
- Role/title text: SHIELD TACTICIAN
- Colour: RGB 89, 151, 240
- Duel mode style (DuelCatalog158): Shield spacing and timed defense turn into grounded pressure.

## Stats
- Health: 230 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 9

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Ricochet Shield | Throw the shield at an enemy near your crosshair. It curves after them (it can be outrun) and ricochets to up to two more enemies. | see description | 11 |
| C | Freedom Rush | Lead with the shield through a grounded forward charge. | see description | 10 |
| V | Vibranium Counter | Raise the shield: any hit in the next second is negated and answered with a dash, bash and launch. | see description | 16 |
| G | Liberty Breaker | Sweep the shield around you, vault, and land a powerful descending shield strike. | see description | 24 |
| RMB | Tactical Tumble | A quick acrobatic evade with a short distance and low cooldown. | see description | 6 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Tactical Tumble. A quick acrobatic evade with a short distance and low cooldown.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- Stealth Captain (Epic, 1000 price): Unmasked Steve Rogers in a navy and silver covert-operations uniform. Source: Skin134.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: CatalogTuning097, ExpansionCatalog089, Motion097

Related: [Heroes index](INDEX.md), [Marvel heroes](Marvel.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Captain%20America.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

## Cutscene v269 "Liberty Breaker" (2026-10-16)
- 40 s, live (UltimateConfig101 CaptainAmerica profile LIBERTY BREAKER, damage 32.00; V132 CaptainAmerica=CapDirector269). Ruined highway bridge at overcast dawn (CaptainAmerica269Assets Bridge 376 / FX 55).
- Beats: Vibranium Counter spark ring, dash-bash ("I can do this all day.") -> vault over an upturned car -> shield fight with tumble and knee kick -> Ricochet Shield off a car door, truss pillar and deck, two hits, catch -> Freedom Rush into a car (crumples) -> shield sweep, vault off the car roof, descending shield strike 32.00, star-blue deck cracks -> "Not today.".
- Known: shield disc clips into the foe/Cap on ~145 frames (R6 arm + 3-stud disc); no audio cues yet (key CaptainAmerica269).

- 2026-10-17 fluidity re-author: one retime (strikes full speed, recoveries get the time; fight beats ~0.25 -> ~0.47 s apart; ricochet flight at 3/4 speed so each bounce reads; roof wait compressed), every skid -> planted steps (dash, runs, fight, rush, roof spin, rise), foe hit reactions are steps, 26 deg/frame limiter, hit-accent bounce + per-hit camera shake removed, tumble clears the haymaker, new uppercut contact pose. Joint steps >30 deg 108/64 -> 6/10 (>45 deg 21/12 -> 0/0); planted-foot slides 410/293 -> 3/0; shield clipping 95/50 -> 46/23 frames. Remaining: uppercut head overlap (9.5, 13.0 s), rear-foot slide after the 13.0 uppercut, R6 swing-foot scrapes. Old data ServerStorage.CaptainAmerica269Data_prefluid.

<!-- motion-atlas-character-research -->
## Current research route — 2026-10-17

[Version-specific combat profile](../Motion%20Atlas/Character%20Combat%20Profiles/Captain%20America%20-%20shield%20ownership%20and%20grounded%20initiative.md) · [Related production exercise](../../14%20Studio%20Production/Motion%20Atlas/Production%20Bridges/01%20Boxing%20support%20meets%20shield%20ownership.md) · [Current owner R6 standard](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)

These are sampled-reference studies and proposals, not a new live-game audit or moveset change. Current G-only control-denial and non-mesh VFX rules take precedence over conflicting historical descriptions above.
<!-- /motion-atlas-character-research -->
