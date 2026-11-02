---
title: "Aang"
tags: [hero, other]
aliases: [Aang]
---
# Aang

## Identity
- Franchise: Avatar: The Last Airbender
- Internal id: `Aang`
- In-game display name: Aang
- Role/title text: MASTER OF FOUR ELEMENTS
- Colour: RGB 129, 223, 239
- Duel mode style (DuelCatalog158): Four elements; water controls reach, earth launches, fire travels.

## Stats
- Health: 210 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 7

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Water Whip | Draw water out of the air and lash it across an 18-stud arc in front of you: 22 damage and a slow. | 22 | 11 |
| C | Earth Launch | Stomp a stone slab out of the ground and punch it along your aim. It shatters on whatever it hits: 26 damage in a small burst. | 26 | 13 |
| V | Fire Kick | A spinning kick that throws a wide crescent of fire forward, burning every enemy it passes for 24 damage. | 24 | 15 |
| G | Avatar State | Your tattoos and eyes blaze white. Rise inside an air vortex while water, earth, fire and air gather around you, then release them in a 14-stud ring that hits everything for 44 damage. You take less damage while it builds. | 44 | 28 |
| RMB | Air Scooter | Spin a ball of air under your feet and zoom about 20 studs along your aim, balanced on top of it. | see description | 7 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Air Scooter. Spin a ball of air under your feet and zoom about 20 studs along your aim, balanced on top of it.

## Ultimate
- Name: BALANCE BEYOND THE ELEMENTS
- Duration: 30 s
- Damage: 100 at 24.5 s (impact at 24.5 s)
- Config: UltimateConfig101

**Beats:**
- 0.35 line; 2.2 redirect.
- 3.0 earth (columns 4.1-5.4); 7.0 water (ice at 8.45).
- 11.8 fire hit; 12.6 air lift; 14.35 eyes glow.
- 16.8 air sphere; 18.0 four elements.
- 22.0 vision; 24.5 pulse and damage.
- 26.0 balance; 28.3 "It's over."; 30.0 end.

**Effects:** AangFX188: AirSpiral, AirFunnel, GustRing, layered Core, FireBurst.

**Modules/director:** AangDirector188, AangChoreography188, AangFX188, AangSet188, AangSound188, CineSet132.

## Skins
- No skins found in the Skin modules.

## Status
- Ultimate: Three review rounds, no blockers. Wrist grip overlaps by 0.27 studs; the staff crosses the head arrow at 8.8-11; no dedicated 4:3 final camera; water and fire sounds are substitutes. Unverified: TTS load timing, giant readability at the vision brightness, performance. The G5 install notes say nothing has been run in Roblox Studio yet. G5 only replaces the FX module with Blender meshes (each under 10k tris, one 512x512 atlas); directors, timing, damage and camera are unchanged, and every mesh falls back to the original part if its asset is missing.
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog134A, Catalog135D, Cues135D, Duel170H08, Motion134A, Motion135D

Related: [Heroes index](INDEX.md), [Other heroes](Other.md)
- 2026-10-11: ultimate animation smoothed in the Choreography188 module (twitch fix, see Timeline).


## Research references — 2026-10-15

[Character identity and signature staging](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Character%20identity%20and%20signature%20staging.md) adds sampled footage and original production guidance. This is research, not a current Studio audit or an approved moveset/animation change.

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Aang.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->
