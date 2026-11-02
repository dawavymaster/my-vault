---
title: "Trump"
tags: [hero, other]
aliases: [Trump]
---
# Trump

## Identity
- Franchise: Real people
- Internal id: `Trump`
- In-game display name: TRUMP
- Role/title text: SUPPORT COMMANDER (from DuelCatalog158)
- Colour: RGB 255, 210, 108
- Duel mode style (DuelCatalog158): Money volleys and finite escorts build toward a planted satellite lane.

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
| X | Money & Gold | unknown | unknown | 12 |
| C | Secret Service | unknown | unknown | 16 |
| V | Missile Flyover | unknown | unknown | 20 |
| G | Satellite Ray | unknown | unknown | 28 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

Duel mode kit (DuelCatalog158, 2D duel mode; damage is on the duel health scale, not the arena scale):

| Key | Move | Description | Duel damage | Duel cooldown (s) |
|---|---|---|---|---|
| X | Money & Gold | Fire 4 lane projectiles for 90 total damage. 28-stud reach; jump or guard the approach. | 90 | 7 |
| C | Secret Service | Call 3 short-lived strikes within 20 studs for 93 total damage. Each arrives on a fixed, readable beat. | 93 | 9 |
| V | Missile Flyover | Mark a 4.5-stud zone within 22 studs; after a visible warning it deals 103 total damage in 4 hits. | 103 | 10 |
| G | Satellite Ray | Commit to a 31-stud sustained lane beam: 6 ticks, 179 total damage. Recovery leaves an opening. | 179 | 22 |
| Q | Executive Order | Focus for 4.5 seconds: +11% damage and +8% speed. The cast can be punished. | 0 | 12 |

## Special
- Special key move: unknown (legacy hero, not in the shared catalog).

## Ultimate
- Name: THE ART OF THE ENTRANCE
- Duration: 154.82 s
- Damage: 100 at 154.32 s (impact at 135.92 s)
- Config: UltimateConfig101

**Beats:**
Authored seconds out of 123, stretched by a time warp to 154.82 real seconds:
- 0 plaza; 3.1-7.1 spotlight clicks; 7.2 the arena builds itself.
- 16.6 the walk in; 25.8 motorcade.
- 35.6 podium and microphone; 45.0 blast.
- 47.0 gold elevator; 52.4 tower; 56.4 roof; 62.62 trapdoor; 63.3 boardroom.
- 72.3 garage, chase 78-83; 84.6 helicopter.
- 88.9 final stage; 100.0 fire; 101.1 sky; 106.5 impact.
- 118.0 drives off; 122.2 everything off.

**Effects:** Volumetric spotlight cones, a lacquer-and-gold podium with no text, 110 foil confetti pieces (40 on Low), crest sound rings, scorched crater with gold shards.

**Modules/director:** EntranceDirector132, EntranceChoreography132, EntranceFX132, EntranceStage132.

## Skins
- No skins found in the Skin modules.

## Status
- Ultimate: Config entry is labelled v126; whether 154.82 s matches the warp's real duration is unknown. Bloom may stack across 20 cones; check frame time with 110 confetti meshes. The G3 install notes say none of the October 2026 rework has been run in Roblox Studio yet. It is additive: if the hero's 189Assets folder is missing, the old effects are built instead.
- Legacy hero: kit comes from CopyCatalog133 and its own server script, not from HeroCatalog084, so descriptions, role text and per-move damage are unknown here.
- Other known issues: none recorded in the sources.
- Defined or referenced in: CopyCatalog133

Related: [Heroes index](INDEX.md), [Other heroes](Other.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Trump.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->
