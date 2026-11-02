---
title: "Doctor Octopus"
tags: [hero, marvel]
aliases: [DoctorOctopus]
---
# Doctor Octopus

## Identity
- Franchise: Marvel
- Internal id: `DoctorOctopus`
- In-game display name: DOCTOR OCTOPUS
- Role/title text: FOUR-ARM ENGINEER
- Colour: RGB 255, 187, 66
- Duel mode style (DuelCatalog158): Mechanical arms threaten extended melee range and catch advances.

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
| X | Pincer Barrage | All four arms strike one after another into the cone in front of you, out to 12 studs: 4 hits of 7. The last one knocks back. | see description | 11 |
| C | Steel Embrace | One arm shoots out along your aim (26 studs) and clamps the first enemy it meets (8), drags them in and slams them into the floor twice (9 + 9). | see description | 14 |
| V | Wall of Arms | The arms weave a spinning shield for 1.2 seconds: melee hits and abilities from the front are stopped, and each attacker is swatted away (22). | see description | 16 |
| G | Octavius Overdrive | Rise on the lower arms while the others sweep, pinch and hammer everything within 13 studs (6 hits of 5), ripping up the floor; then all four arms slam down (16). | see description | 29 |
| RMB | Mechanical Stride | The lower arms plant and vault you about 16 studs along your aim in a high arc. | see description | 7 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Mechanical Stride. The lower arms plant and vault you about 16 studs along your aim in a high arc.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog135J, Catalog157, Cues135J, Motion135J, Motion157

Related: [Heroes index](INDEX.md), [Marvel heroes](Marvel.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Doctor%20Octopus.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

## Cutscene v275 "Octavius Overdrive" (2026-10-17)
- 40 s, live (UltimateConfig101 DoctorOctopus profile OCTAVIUS OVERDRIVE, damage 32.00; V132 DoctorOctopus=OckDirector275). Night fusion-reactor lab (DoctorOctopus275Assets Lab 276 / FX 69).
- Beats: pincer catches the fist, clamp, hurl ("Intelligence always wins.") -> walks out of the reactor glow on four arms, legs dangling -> four-arm pincer barrage, Wall of Arms swat -> Steel Embrace clamp + two slams -> Mechanical Stride vault, leg sweep -> rises on two arms, six Overdrive hits, floor gouges, all four slam 32.00 (amber shock ring, plates flip) -> adjusts glasses, "You could have been a great scientist.".
- Arms are fixed-length IK chains (no stretch), claws land exactly; Ock 0 joint pops / slides. Known: arms pass through his own body ~64 frames. No gore.
