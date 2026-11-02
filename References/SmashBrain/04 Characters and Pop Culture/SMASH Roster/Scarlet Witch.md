---
title: "Scarlet Witch"
tags: [hero, marvel]
aliases: [ScarletWitch]
---
# Scarlet Witch

## Identity
- Franchise: Marvel
- Internal id: `ScarletWitch`
- In-game display name: SCARLET WITCH
- Role/title text: CHAOS SORCERESS
- Colour: RGB 246, 57, 93
- Duel mode style (DuelCatalog158): Hex projectiles and conspicuous reality zones limit escape routes.

## Stats
- Health: 205 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 8

## Movement
- Flight: yes, toggled with the special key. Flight speed 28, flight sprint 38; flight meter 3.2 s, refills on the ground.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Hex Bolt | Weave chaos magic between your hands and hurl a twisting hex bolt. It bursts on impact. | see description | 10 |
| C | Telekinetic Hold | Seize the enemy you're looking at in a telekinetic grip, lift them helpless into the air, then hurl them into the ground. | see description | 15 |
| V | Hex Field | Paint a hex onto reality; when it closes, everyone inside is blasted and left slowed and glitching. | see description | 16 |
| G | Reality Rupture | Hold to aim. Tear reality open at the marked spot - shards of it drag enemies in - then crush it shut in a chaos explosion. | see description | 28 |
| RMB | Chaos Flight | Toggle flight, carried on a halo of chaos magic. | see description | 2 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Chaos Flight. Toggle flight, carried on a halo of chaos magic.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog133B, Catalog135B, Cues135B, Duel170H05, Motion133B, Motion135B

Related: [Heroes index](INDEX.md), [Marvel heroes](Marvel.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Scarlet%20Witch.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

## Cutscene v274 "Reality Rupture" (2026-10-17)
- 40 s, live (UltimateConfig101 ScarletWitch profile REALITY RUPTURE, damage 32.00; V132 ScarletWitch=WandaDirector274). Glitching Westview street at dusk under a fractured scarlet hex dome (ScarletWitch274Assets Westview 403 / FX 127).
- Beats: freezes the foe mid-swing ("You don't belong here.") -> floats down on a chaos halo -> three hex bolts (weave, draw back, release each) -> air side-step, telekinetic grab, lift, slow spin, slam; a street lamp bends toward her -> hex field draws and blasts, houses glitch, sky cracks -> rises, tears a rift, shards drag the foe in, crushes it shut 32.00 chaos explosion -> street resets, soft landing, "No more.".
- Built with the fluidity rules: 0 joint pops, 0 slides, no crowded beats. Previewed grab + explosion.
