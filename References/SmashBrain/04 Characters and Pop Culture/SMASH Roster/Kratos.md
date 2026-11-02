---
title: "Kratos"
tags: [hero, other]
aliases: [Kratos]
---
# Kratos

## Identity
- Franchise: Video games
- Internal id: `Kratos`
- In-game display name: KRATOS
- Role/title text: SPARTAN WEAPON MASTER (from DuelCatalog158)
- Colour: RGB 255, 163, 72
- Duel mode style (DuelCatalog158): Returning axe reach, chained blades, and heavy rising punishments.

## Stats
- Health: 200 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: unknown

## Movement
- Flight: no flight toggle in the catalog (legacy hero; unknown).
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Axe Throw | unknown | unknown | 12 |
| C | Blades of Chaos | unknown | unknown | 16 |
| V | Spartan Rage | unknown | unknown | 18 |
| G | Skyfall Execution | unknown | unknown | 28 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

Duel mode kit (DuelCatalog158, 2D duel mode; damage is on the duel health scale, not the arena scale):

| Key | Move | Description | Duel damage | Duel cooldown (s) |
|---|---|---|---|---|
| X | Axe Throw | Fire 2 lane projectiles for 102 total damage. 27-stud reach; jump or guard the approach. | 102 | 8 |
| C | Blades of Chaos | Strike within 12 studs 4 times for 107 total damage. Spacing outside the reach punishes the commitment. | 107 | 8 |
| V | Spartan Rage | Bring the attack down within 10 studs for 114 total damage over 1 impact. The windup gives time to move. | 114 | 10 |
| G | Skyfall Execution | Lift a nearby opponent with 3 rising hits for 186 total damage; 8-stud reach. | 186 | 22 |
| Q | Guardian Stance | Read an incoming hit during a 0.55-second window and answer for 88 damage. Waiting it out punishes the recovery. Answers close and ranged attacks. | 88 | 11 |

## Special
- Special key move: unknown (legacy hero, not in the shared catalog).

## Ultimate
- Name: THE GHOST OF SPARTA
- Duration: 72.5 s
- Damage: 100 at 72 s (impact at 64.12 s)
- Config: UltimateConfig101

**Beats:**
- 5.35 axe thrown; 8.28 recalled through the enemy; 14.42 headbutt.
- 19.42 Blades of Chaos ignite; 25.42 first slam.
- 32.62 Draupnir forms, spears 33.5-35.3.
- 45.3 ground cracks; 46.6 Spartan Rage; 49.6 leap.
- 61.62 second axe rip; 64.12 impact; 69.3 axe stowed; 70.25 walks away; 72.0 damage.

**Effects:** Forged oval chain links, ice-crescent frost wake, 17 flame-tongue meshes for the rage fire, broken-rim craters with crack web and glowing fissure, hexagonal ice spikes, relief frost sheet.

**Modules/director:** KratosDirector125, KratosChoreography125, KratosFX125, KratosStage125 (whether KratosPoseTrack is used: unknown).

## Skins
- No skins found in the Skin modules.

## Status
- Ultimate: The frost wake assumes the axe frame sits at the grip; check the rage-flame height. The G3 install notes say none of the October 2026 rework has been run in Roblox Studio yet. It is additive: if the hero's 189Assets folder is missing, the old effects are built instead.
- Legacy hero: kit comes from CopyCatalog133 and its own server script, not from HeroCatalog084, so descriptions, role text and per-move damage are unknown here.
- Other known issues: none recorded in the sources.
- Defined or referenced in: CopyCatalog133, Motion097
- Server scripts: Kratos

Related: [Heroes index](INDEX.md), [Other heroes](Other.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Kratos.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->
