---
title: "Sonic"
tags: [hero, other]
aliases: [Sonic]
---
# Sonic

## Identity
- Franchise: Video games
- Internal id: `Sonic`
- In-game display name: Sonic
- Role/title text: THE BLUE BLUR
- Colour: RGB 47, 136, 255
- Duel mode style (DuelCatalog158): Fast rolling commits and wind control; speed has punishable endings.

## Stats
- Health: 205 (base HP; +100 on 2026-10-11)
- Speed tier: blur (walk 21, sprint 36, SpeedPolicy135)
- Base punch (M1) damage: 7

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 21, sprint 36.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Homing Attack | Curl into a spinning ball and home in on the enemy under your crosshair (up to 30 studs) along a curving path. 22 damage, then you bounce high off them. | 22 | 10 |
| C | Spin Dash | Rev up in place as a whirling ball, then launch down a 24-stud lane. Everyone you roll over takes 24 damage and gets bowled aside. | 24 | 12 |
| V | Sonic Wind | Dash to the spot under your crosshair (up to 20 studs) and run rings around it until a blue tornado rises: it drags in, batters and finally launches everyone inside. 24 damage. | 24 | 15 |
| G | Super Sonic | The Chaos Emeralds answer: turn golden and blitz through every enemy within 16 studs in six blinding passes, then land in a burst of light. Up to 46 damage; you take half damage while golden. | 46 | 28 |
| RMB | Boost | Break the sound barrier: a sonic boom bursts behind you and you rocket 22 studs along your aim in a blue streak, bowling aside anyone in the way for 8 damage. | 8 | 6 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Boost. Break the sound barrier: a sonic boom bursts behind you and you rocket 22 studs along your aim in a blue streak, bowling aside anyone in the way for 8 damage.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog134A, Catalog135E, Catalog135K, Catalog156, Catalog157, Cues135E, Cues135K, Duel170H11, ExpansionCatalog089, Motion134A, Motion135E, Motion135K

## Ultimate cutscene v280 "Super Sonic" (2026-10-17, live)
- 40 s, damage at contact 32.00. Green-hill zone with a corkscrew loop. Beats: vanish + tap + BOOST, hill run through the loop, Homing Attack x3 with held bounce apexes, Spin Dash, Sonic Wind tornado, 7 Chaos Emeralds -> Super Sonic, six golden passes, dive, golden burst, wink + thumbs up.
- Files: `Blender/Sonic280/` (contract, out/SonicCine280.lua, env SN280_*, game/). Studio: `SonicDirector280`, `Sonic280Data`, `Sonic280Assets`.
- Unverified: normal-speed motion, real-avatar playtest, sounds (see [Open issues](../../99%20Vault%20Administration/History/Open%20issues.md)).

Related: [Heroes index](INDEX.md), [Other heroes](Other.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Sonic.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->
