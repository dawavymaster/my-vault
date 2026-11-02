---
title: "Ant-Man"
tags: [hero, marvel]
aliases: [AntMan]
---
# Ant-Man

## Identity
- Franchise: Marvel
- Internal id: `AntMan`
- In-game display name: Ant-Man
- Role/title text: SIZE-SHIFTING SKIRMISHER
- Colour: RGB 243, 77, 84
- Duel mode style (DuelCatalog158): Size-changing pressure; giant reach costs startup and recovery.

## Stats
- Health: 205 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 8

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Giant Right Hook | Grow, mark the sweep on the ground, land a 29-damage hook, then shrink straight back. | 29 | 12 |
| C | Subatomic Slip | Shrink, blink around the enemy for a six-punch flurry, then grow into a launching finisher. | see description | 14 |
| V | Rising Scale | Dash in miniature, then expand into a rising 27-damage uppercut. | 27 | 17 |
| G | Giant-Man Stomp | Grow to 2.65 times your base size for six seconds and stomp twice. | see description | 28 |
| RMB | Quantum Bound | Shrink briefly and leap through a longer airborne arc. | see description | 7 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Quantum Bound. Shrink briefly and leap through a longer airborne arc.

## Ultimate
**Current (2026-10-16): v258 "A MATTER OF SCALE" (new, 40 s)**: 100 damage at 31.00 s (giant swat). Source: [CONTRACT.md](../../../Blender/AntMan258/CONTRACT.md).
- Beats: whiff 0.95 (shrinks under the punch), size-pop combo 3.6-11.2 (leaping uppercut, back kick, 6-hit kick flurry popping to 1.47x on each contact, flying-ant ride 7.4-9.75, 3x hammer-fist 9.4, spinning kick 11.2); shrink dive 12.0 -> micro 13.0 -> atomic 14.6 -> quantum 16.2 (one camera rig relative to him, matched at every cut); gather/surge 19.55-20.4; return 21.0-24.0 growing; bursts out as a 20x giant 24.0-25.2, stomp 26.4 throws the foe up, hand scoop/flick 27.6, foe flees and leaps 30.7, giant fist swats him 31.0; shrink back 34.0, land 35.25, helmet tap 35.95, cover 39.5.
- Modules: AntChoreography258 / AntStage258 (micro, atomic, quantum from AntMan258Assets) / AntFX258 (Pym bursts red/blue + size rings, impact stars, flying ant with flapping wings, quantum trail, stomp/emerge/strike shockwaves, dust, debris) / AntDirector258 (rescales the double every frame from the caster scale column) + AntMan258Data. Config retime 40/31; client V132.AntMan = AntDirector258. Backups *_pre258. QAUlt188 OK. NOT visually previewed yet.

**Previous (replaced 2026-10-16): v132**
- Name: A MATTER OF SCALE
- Duration: 32 s
- Damage: 100 at 20.329 s (impact at 20.329 s)
- Config: UltimateConfig101

**Beats:**
- 0.00 helmet tap, "Try keeping track.", red ring wipe; 1.40 park at dusk, pigeons lift off.
- 5.00 fight starts (17 s timeline, fight time): 1.35 vanishes under the punch, 2.85 tiny traversal, 4.85 back to size at contact, 6.45 misdirection, 8.30 his shadow arrives first, 10.65 giant scale, 12.20 giant finish, 13.75 normal size, 15.55 "That usually works."
- 20.329 damage.
- 24.88 salutes the ants; 30.40 ring wipe back to the arena.

**Effects:** Segmented Pym rings, double-crest pulse band, punch-burst star, faceted spark beads, slab/asphalt/kerb debris, red quantum vortex with a light. 10 objects, 18,312 tris.

**Modules/director:** AntManDirector132, AntManChoreography132, AntManFX132, AntManSet132, CineRig122, CinematicMath101.

## Skins
- No skins found in the Skin modules.

## Status
- Ultimate: Selene: 0 errors, 4 warnings. The asphalt texture may read as concrete. The G4 install notes (undated) say none of the October 2026 rework has been run in Roblox Studio yet. First-playtest checks: mesh orientation (assumes -Z forward, Y up), a texture on an opaque MeshPart overrides its Color, ForceField brightness may need tuning, and a client without the asset folder plays the original effects.
- Other known issues: none recorded in the sources.
- Defined or referenced in: CatalogTuning097, ExpansionCatalog089

Related: [Heroes index](INDEX.md), [Marvel heroes](Marvel.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Ant-Man.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

- 2026-10-16 fluidity re-author: flurry 6 -> 3 hits 0.6 s apart (hop, 5-frame grow into wind-up, strike, hold, shrink), every size pop 4-5 frames, tiny runs replaced by readable leaps (dodge, onto the arm, hops up the arm, dive between the legs), 13-17 Hz tremble -> 3-4 Hz, spin kick 439 -> 180 deg, footstep solver with lift-move-plant arcs, one camera shot per flurry hit. Joint steps >30 deg 399/81 -> 6/3, planted-foot slides 166/345 -> 22/70; contact stays 31.00 (server timing). Old data ServerStorage.AntMan258Data_prefluid.
