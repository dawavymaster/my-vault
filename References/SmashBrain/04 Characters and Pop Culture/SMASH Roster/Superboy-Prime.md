---
title: "Superboy-Prime"
tags: [hero, dc]
aliases: [SuperboyPrime]
---
# Superboy-Prime

## Identity
- Franchise: DC
- Internal id: `SuperboyPrime`
- In-game display name: SUPERBOY-PRIME
- Role/title text: THE BOY OF STEEL UNBOUND
- Colour: RGB 255, 48, 40

## Stats
- Health: 235 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 10

## Movement
- Flight: no free flight. Walks normally and sprints like Superman (flight pose at sprint speed).
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Reality Punch | Gather raging power until the air cracks, then throw a punch that splits reality: a 22-stud shockwave cone, 34 damage and a heavy knockback. | 34 | 12 |
| C | Crisis Impact | Blitz an enemy within 12 studs. On hit: impact frame, then they are sent flying and crash into the nearest wall or the ground, leaving a crater. 24 + 16 crash damage. | 24 | 15 |
| V | Heat Vision | Twin heat beams track your aim for one second, scorching the ground. Up to 30 damage. Cover blocks the beams. | 30 | 13 |
| G | Prime Cataclysm | Leap into the sky, charge a furious aura and dive into the ground: an 18-stud crater blast, 44 damage and a launch. | 44 | 28 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- No special-key move (the catalog notes no Q or RMB move).

## Ultimate
- Name: IT'S PRIME-TIME
- Duration: 45 s
- Damage: 100 at 37 s (impact at 37 s)
- Config: UltimateConfig101

**Beats:**
- 0.35 grab; 0.95 line; 3.9 fracture punch; 7.0 drag through the opening.
- 9.45 swap to the galaxy set; 10.9-14.9 three futures.
- 16.0 comic world, strike at 20.55.
- 22.0 reverse time, catch at 25.6.
- 28.0 false victory; 30.0 escape catch.
- 33.0 finisher; 37.0 contact and damage; cascade 37.15-38.6.
- 39.0 back in the arena; feet land 40.85-41.0; 42-44.85 final pose; 45.0 end.

**Effects:** PrimeFX184 replaced: HeatCore and HeatSheath heat-vision jets (new), RealityCrack, ImpactStar, a Shockwave torus restoring the disabled pressure ring, Corona replacing the sun card.

**Modules/director:** PrimeDirector184, PrimeChoreography184, PrimeFX184, PrimeSet184, PrimeSound184, PrimeActor184, PrimeAssets184, PrimeFracture185, CineSet132.

## Skins
- No skins found in the Skin modules.

## Status
- Ultimate: The 45 s v185 version superseded the 14 s spec; a comment in UltimateConfig101 still says 14.0 s (stale). No review file, so other issues unknown. The G5 install notes say nothing has been run in Roblox Studio yet. G5 only replaces the FX module with Blender meshes (each under 10k tris, one 512x512 atlas); directors, timing, damage and camera are unchanged, and every mesh falls back to the original part if its asset is missing.
- Other known issues: none recorded in the sources.
- Defined or referenced in: CatalogPrime180

Related: [Heroes index](INDEX.md), [DC heroes](DC.md)


## Research session 4 — 2026-10-15

[Identity discipline study](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Thragg%20presence%20and%20character%20identity%20discipline.md) adds publisher-backed Earth-Prime identity context. Motion coverage remains pending; no live changes.

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Superboy-Prime.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->
