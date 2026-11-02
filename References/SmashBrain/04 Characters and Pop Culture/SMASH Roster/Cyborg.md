---
title: "Cyborg"
tags: [hero, dc]
aliases: [Cyborg]
---
# Cyborg

## Identity
- Franchise: DC
- Internal id: `Cyborg`
- In-game display name: CYBORG
- Role/title text: SONIC ARTILLERY
- Colour: RGB 100, 222, 255
- Duel mode style (DuelCatalog158): Planted sonic artillery with piston and thruster repositioning.

## Stats
- Health: 235 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 9

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Sonic Cannon | The forearm unfolds into the sonic cannon: a continuous white-blue beam follows your crosshair for 1.4 seconds, seven ticks of 4 damage. | 4 | 12 |
| C | Piston Rush | Boosters drive you up to 22 studs along your aim into a rising piston uppercut: 26 damage and a launch. | 26 | 12 |
| V | Micro-Missile Salvo | The shoulder pod opens and fires four micro-missiles that curve in on your aim point: 6.5 damage each in a small blast. | 6.5 | 15 |
| G | BOOYAH! | Plant, lock both arms into one huge cannon and charge for 1.2 seconds while the floor cracks, then fire a wide sonic blast along your aim: 46 damage, a knockdown, and it breaks cover. | 46 | 28 |
| RMB | Vector Boost | Back thrusters fire: a 17-stud jet dodge the way you are moving, or straight backward if you are standing still. | see description | 6 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Vector Boost. Back thrusters fire: a 17-stud jet dodge the way you are moving, or straight backward if you are standing still.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog135K, Catalog156, Cues135K, Motion135K, Motion156

Related: [Heroes index](INDEX.md), [DC heroes](DC.md)


## Research session 4 — 2026-10-15

[Sentry power states and Cyborg machinery](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Sentry%20power%20states%20and%20Cyborg%20machinery.md) adds 32 inspected stills and original production guidance. Victor Stone target; Injustice 2 Cyborg HUD and portrayal inspected, not Cyborg Superman. Research only; no live animation or gameplay changes.

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Cyborg.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

## Cutscene v277 "BOOYAH!" (2026-10-17)
- 40 s, live (UltimateConfig101 Cyborg profile BOOYAH!, damage 32.00; V132 Cyborg=CyborgDirector277). Night tech-tower rooftop pad over a city (Cyborg277Assets Tower 285 / FX 126).
- Beats: forearm block, Vector Boost back, forearm unfolds into the sonic cannon, pulse ("Time to upgrade.") -> thruster descent onto the pad, eye scan -> three heavy punches, sonic cannon beam with travelling rings -> shoulder pod, 4 micro-missiles one after another -> Piston Rush uppercut, boost back -> plant, both arms merge into one huge cannon, 4+ s charge with pad cracks, fire 31.8, contact 32.00 stacked cyan rings + shock wave -> cannon folds, "BOOYAH!".
- Cannon pieces unfold in Order from the manifest stowed poses. Previewed beam + blast. Known: two foot slides (8.4 s Cyborg, 0.67 s foe), cramped punch framing.
