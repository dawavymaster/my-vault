---
title: "Ghost Rider"
tags: [hero, marvel]
aliases: [GhostRider]
---
# Ghost Rider

## Identity
- Franchise: Marvel
- Internal id: `GhostRider`
- In-game display name: GHOST RIDER
- Role/title text: SPIRIT OF VENGEANCE
- Colour: RGB 255, 116, 30
- Duel mode style (DuelCatalog158): Hellfire and a long chain draw opponents into short-range judgment.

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
| X | Hellfire Lash | Swing the full length of the burning chain in a wide arc, out to 14 studs: 24 damage, then the fire burns twice more for 3. | 24 | 11 |
| C | Chain Hook | Throw the chain along your aim (30 studs). It hooks the first enemy for 8, drags them to you, and you uppercut them for 16. Blocking stops the drag. | see description | 13 |
| V | Hellcycle | A motorcycle of fire and bone forms under you: ride 34 studs along your aim straight through enemies for 26 and a knockdown, leaving a road of fire. | see description | 16 |
| G | Penance Stare | Grab the enemy in front of you (12 studs) by the collar, lift them to your eye line and stare. Hellfire pours through them for 1.6 seconds: 46 in total. Then you drop them. | see description | 28 |
| RMB | Hellfire Step | A burning dash of 15 studs (the way you are moving, or forward). The flames you leave behind burn enemies standing in them: two ticks of 3. | see description | 8 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Hellfire Step. A burning dash of 15 studs (the way you are moving, or forward). The flames you leave behind burn enemies standing in them: two ticks of 3.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog135I, Catalog157, Cues135I, Motion135I

Related: [Heroes index](INDEX.md), [Marvel heroes](Marvel.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Ghost%20Rider.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

## Cutscene v276 "Penance Stare" (2026-10-17)
- 40 s, live (UltimateConfig101 GhostRider profile PENANCE STARE, damage 32.00; V132 GhostRider=RiderDirector276). Moonlit desert highway with a burnt-out gas station and mesas (GhostRider276Assets Highway 269 / FX 81).
- Beats: punch does nothing, skull ignites, chain hook yank ("Your soul is stained.") -> walks out of a wall of fire, chain dragging sparks -> two Hellfire Lashes, leg whip -> Hellcycle forms, rides through the foe, U-turn leaving a road of fire -> chain hook drag + uppercut, Hellfire Step -> Penance Stare: collar lift, 3 s stare, light streams into the eyes, peak 32.00 with a flame ring -> drop, walks to the bike, "Look into my eyes.".
- No gore (stare = light only). Rider 0 joint pops. Known: chain loops pass through the foe on some frames (12-point curve too coarse).
