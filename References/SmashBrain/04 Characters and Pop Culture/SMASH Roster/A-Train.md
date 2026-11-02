---
title: "A-Train"
tags: [hero, other]
aliases: [ATrain]
---
# A-Train

## Identity
- Franchise: The Boys (Amazon series)
- Internal id: `ATrain`
- In-game display name: A-Train
- Role/title text: THE FASTEST MAN ALIVE
- Colour: RGB 79, 165, 255
- Duel mode style (DuelCatalog158): Fast, linear pressure; dash commitments are punishable on a miss.

## Stats
- Health: 205 (base HP; +100 on 2026-10-11)
- Speed tier: swift (walk 17, sprint 28, SpeedPolicy135)
- Base punch (M1) damage: 7

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 17, sprint 28.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Freight Train | Drop into a sprinter's crouch and explode into a 24-stud shoulder tackle that ploughs through everyone in the lane. Breaks the sound barrier. | see description | 11 |
| C | Blur Barrage | Six punches too fast to see on the enemy in front of you. The last one knocks them back. | see description | 13 |
| V | Lane Change | Cut around the enemy you're looking at in a zigzag of afterimages and hit them from behind. | see description | 15 |
| G | Runaway Train | Grab the enemy in front of you and sprint 30 studs carrying them, then drive them into the ground - or the first wall in the way. A missed grab refunds most of the cooldown. | see description | 27 |
| Q | Compound V | Inject a dose of Compound V: 10 seconds of roughly double speed. Your veins glow blue and you leave a speed trail. | see description | 24 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: Q. Move: Compound V. Inject a dose of Compound V: 10 seconds of roughly double speed. Your veins glow blue and you leave a speed trail.

## Ultimate
- Name: CAN'T STOP THE A-TRAIN
- Duration: 83.2 s
- Damage: 100 at 71.3 s (impact at 71.3 s)
- Config: UltimateConfig101

**Beats:**
Screen time and world time run on separate clocks:
- 0.47 pickup in the arena; 1.2 cut to a freight rail yard at golden hour.
- 10.2 launch; 13.3 A-Train Time #1 (time slows to 0.02x).
- 19.6 punch #1; 27.45 clothesline; 34.3 snap inside the ring.
- 39.6 forearm to the back; 42.16 kick off the mound; 45.4 hammer throw; 48.8 punch from the other side.
- 49.0 the world stops; 68.0 launch; 71.3 final impact and damage.
- 82.6 placement; 83.2 end.

**Effects:** ATrainFX163 replaced: 8 crackling SpeedBolt meshes, AfterRibbon smear, a pool of 10 ShockRings, BoomCone, ShockSheet, AsphaltShards.

**Modules/director:** ATrainDirector163, ATrainChoreography163, ATrainFX163, ATrainSound163, ATrainSet163, CineRig122, CineSet132, CinematicMath101.

## Skins
- No skins found in the Skin modules.

## Status
- Ultimate: Unknown (no review file). The G5 install notes say nothing has been run in Roblox Studio yet. G5 only replaces the FX module with Blender meshes (each under 10k tris, one 512x512 atlas); directors, timing, damage and camera are unchanged, and every mesh falls back to the original part if its asset is missing.
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog134B, Catalog135G, Cues135G, Duel170H14, Motion134B, Motion135G

Related: [Heroes index](INDEX.md), [Other heroes](Other.md)

## Note (2026-10-10)
- A-Train's movement is server-swept: his AssemblyLinearVelocity stays ~0 while running. Any effect that needs his speed must measure root travel per frame.
- Has a blue running blur and blue idle twitch (Cues135F dressSpeed189), plus his own trail/veins in Cues135G.
- 2026-10-10: the blue blur now lives inside A-Train's own look script (Cues135G dressATrain, `ATrainBlur189`), copied from Reverse-Flash's red blur. Cues135F skips A-Train to avoid doubles.

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/A-Train.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->
