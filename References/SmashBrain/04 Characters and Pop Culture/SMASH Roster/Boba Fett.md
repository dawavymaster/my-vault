---
title: "Boba Fett"
tags: [hero, other]
aliases: [BobaFett]
---
# Boba Fett

## Identity
- Franchise: Star Wars
- Internal id: `BobaFett`
- In-game display name: BOBA FETT
- Role/title text: MANDALORIAN HUNTER
- Colour: RGB 133, 185, 116
- Duel mode style (DuelCatalog158): Rocket volleys, a short flame lane, and a cable setup.

## Stats
- Health: 215 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 6

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Wrist Rocket | A salvo of six mini rockets on wild converging paths. | see description | 12 |
| C | Flamethrower | Sweep a continuous 20-stud flamethrower with your crosshair for 1.2 seconds. | see description | 15 |
| V | Cable Snare | A quick forward burst, then the cable yanks the target in for a strike. | see description | 16 |
| G | Slave I Pass | Slave I roars overhead and drops three seismic charges. | see description | 31 |
| RMB | Jetpack Flight | Hold RMB to fly toward your crosshair for up to 1.8 seconds. Aim to steer; release to brake. Maximum 68 studs. | see description | 11 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Jetpack Flight. Hold RMB to fly toward your crosshair for up to 1.8 seconds. Aim to steer; release to brake. Maximum 68 studs.

## Ultimate
- Name: NO ESCAPE
- Duration: 32 s
- Damage: 100 at 19.85 s (impact at 19.85 s)
- Config: UltimateConfig101

**Beats:**
- 0.00 jetpack burst, wall of dust; 1.40 canyon at golden hour, lands on the jets; 4.40 "NO ESCAPE".
- 5.60 fight starts: first shots about 6.9, flamethrower about 8.8, tether and pull about 10.8, jetpack hop about 12.8, missile lock about 14.8, launch about 17.8.
- 19.85 explosion and damage.
- 22.00 walks out of the smoke, "Bounty complete."; 30.40 gust of sand, back to the arena.

**Effects:** Jet core and flame, smoke trail under each nozzle, flamethrower jet and core, missile model with exhaust and a smoke trail of up to 16 segments. 8 objects, 19,738 tris.

**Modules/director:** BobaDirector132, BobaChoreography132 (untouched to keep its Studio fix, a Vector3 guard on the foot lookup), BobaFX132, BobaSet132, CineRig122, CinematicMath101.

## Skins
- No skins found in the Skin modules.

## Status
- Ultimate: Selene: 0 errors, 2 warnings. Smoke trails may look medium grey. The G4 install notes (undated) say none of the October 2026 rework has been run in Roblox Studio yet. First-playtest checks: mesh orientation (assumes -Z forward, Y up), a texture on an opaque MeshPart overrides its Color, ForceField brightness may need tuning, and a client without the asset folder plays the original effects.
- Other known issues: none recorded in the sources.
- Defined or referenced in: CatalogTuning097, ExpansionCatalog089, Motion097

Related: [Heroes index](INDEX.md), [Other heroes](Other.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Boba%20Fett.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->
