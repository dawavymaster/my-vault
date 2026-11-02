---
title: "Isagi Yoichi"
tags: [hero, anime]
aliases: [Isagi]
---
# Isagi Yoichi

## Identity
- Franchise: Blue Lock
- Internal id: `Isagi`
- In-game display name: ISAGI YOICHI
- Role/title text: PRECISION STRIKER (from DuelCatalog158)
- Colour: RGB 81, 219, 255
- Duel mode style (DuelCatalog158): Reading the lane creates a short power window for direct football shots.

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
| X | Metavision | unknown | unknown | 28 |
| C | Direct Shot | unknown | unknown | 12 |
| V | Off-ball Movement | unknown | unknown | 18 |
| G | Twin Gun Volley | unknown | unknown | 28 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

Duel mode kit (DuelCatalog158, 2D duel mode; damage is on the duel health scale, not the arena scale):

| Key | Move | Description | Duel damage | Duel cooldown (s) |
|---|---|---|---|---|
| X | Meta Vision | Focus for 4.5 seconds: +14% damage and +5% speed. The cast can be punished. | 0 | 12 |
| C | Direct Shot | Fire one lane projectile for 97 total damage. 30-stud reach; jump or guard the approach. | 97 | 7 |
| V | Off-Ball Movement | Advance 13 studs through the lane and strike 2 times for 88 total damage. A miss leaves recovery. | 88 | 8 |
| G | Twin Gun Volley | Fire 2 lane projectiles for 176 total damage. 31-stud reach; jump or guard the approach. | 176 | 21 |
| Q | Blind-Side Feint | Move 11 studs along the lane, then recover. This movement grants no damage immunity. | 0 | 5 |

## Special
- Special key move: unknown (legacy hero, not in the shared catalog).

## Ultimate
- Name: REBORN
- Duration: 30 s
- Damage: 100 at 29.4 s (impact at 24.67 s)
- Config: UltimateConfig101

**Beats:**
- 0 the field; 1.3 medium shot; 2.3 face; 3.05 first eye shot.
- 3.9 into the black room; 4.55 "Blind spot. Off the ball."; 6.35 first click.
- 7.5-10.5 white room; 13.45 blue room and the key piece; 15.1 reconstruction.
- 16.85 "I'll be reborn again and again!"; 18.45 hero shot; 19.75 lock-on.
- 20.7 back to the real pitch; volley contact computed at runtime (impact = contact + 0.6).
- 29.4 damage, then Metavision awakens.

**Effects:** Three-ribbon vortex strike trail, ribbed shock cone with a light, spike-crown impact burst, Metavision lattice plus chevron path, raised ripple rings in the black room, rope-mesh goal nets.

**Modules/director:** IsagiDirector123, IsagiChoreography123, IsagiFX123, IsagiStage123, CineRig122.

## Skins
- No skins found in the Skin modules.

## Status
- Ultimate: Impact time differs between files (choreography 24.4 s, config 24.67 s). Check the Metavision visibility window and z-fighting with the grass. The G3 install notes say none of the October 2026 rework has been run in Roblox Studio yet. It is additive: if the hero's 189Assets folder is missing, the old effects are built instead.
- Legacy hero: kit comes from CopyCatalog133 and its own server script, not from HeroCatalog084, so descriptions, role text and per-move damage are unknown here.
- Other known issues: none recorded in the sources.
- Defined or referenced in: CopyCatalog133
- Server scripts: Isagi

Related: [Heroes index](INDEX.md), [Anime heroes](Anime.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Isagi%20Yoichi.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->
