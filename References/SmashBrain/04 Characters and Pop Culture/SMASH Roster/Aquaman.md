---
title: "Aquaman"
tags: [hero, dc]
aliases: [Aquaman]
---
# Aquaman

## Identity
- Franchise: DC
- Internal id: `Aquaman`
- In-game display name: AQUAMAN
- Role/title text: KING OF ATLANTIS
- Colour: RGB 79, 207, 234
- Duel mode style (DuelCatalog158): Trident reach, sea summons, and a timed water defense.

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
| X | Trident Tether | Throw the trident on a rope of water (up to 30 studs). Where it sticks - an enemy (22 damage) or a wall - you yank yourself to it, landing for 6 more. | 22 | 11 |
| C | Call of the Deep | Command the sea: a great shark bursts out of the floor in front of you and bites through 22 studs along your aim for 26 damage, throwing enemies into the air. | 26 | 13 |
| V | Hydro Aegis | A spinning sphere of hard water surrounds you for 2.5 seconds (50% less damage taken), then shatters into bolts that hit every enemy within 9 studs for 16. | see description | 16 |
| G | Leviathan Breach | Hold to aim. A whirlpool opens in the marked circle and colossal tentacles rise: three lashes drag everyone toward the middle (6 each), then they all slam down for 28. | see description | 29 |
| RMB | Dolphin Dive | Dive into the floor as if it were water and burst out about 16 studs ahead in an arc of spray. Untouchable while under. | see description | 7 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Dolphin Dive. Dive into the floor as if it were water and burst out about 16 studs ahead in an arc of spray. Untouchable while under.

## Ultimate
- Name: THE DEPTHS ANSWER
- Duration: 30 s
- Damage: 100 at 24.4 s (impact at 24.4 s)
- Config: UltimateConfig101

**Beats:**
- 0.5 grab; 1.05 line (subtitle only, no voice recording).
- 3.45 trident strike; 6.0 surface swap; 8.4 Atlantis.
- 11.0 command pulse; 12.6 shark snout.
- 18.3 sweep; 19.4 jaw catch; 22.25 shark release.
- 24.4 judgment and damage.
- 27.0 trident replant; 30.0 end.

**Effects:** AquamanFX188: PoolSurface, WaveCrest, SplashCrown, CrackWeb (keeps the 120 degree gap).

**Modules/director:** AquamanDirector188, AquamanChoreography188, AquamanFX188, AquamanSet188, AquamanSound188, CineSet132.

## Skins
- No skins found in the Skin modules.

## Status
- Ultimate: Review dated 2026-10-09: no P1 items left open. Still open: the trident leads the dive at 6.0; the set is built synchronously at activation; the shark collar looks like telescoping drums. Unverified: light holders on set enter, lighting, FPS. The G5 install notes say nothing has been run in Roblox Studio yet. G5 only replaces the FX module with Blender meshes (each under 10k tris, one 512x512 atlas); directors, timing, damage and camera are unchanged, and every mesh falls back to the original part if its asset is missing.
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog135K, Catalog157, Cues135K, Motion135K

Related: [Heroes index](INDEX.md), [DC heroes](DC.md)

- 2026-10-13: Aquaman VFX 247 (owner: improve Aquaman VFX with Blender): Blender kit Blender/Aquaman247/aq247.py -> ReplicatedStorage.SpiderCombat.Aquaman247Assets (31 meshes, Offset247): shark (body with teeth/gills/fins, hinged jaw, wagging tail) for C Call of the Deep; suckered tentacle segments + curled tip for G Leviathan Breach (plus the cutscene Aquaman188_Whirlpool mesh spinning in the pool); dolphins for the dive/breach; faceted hard-water shards for V shatter; curling water walls for the V raise, shark wake, breach and G slam rim; splash crowns on dive, breach, arrive, splashdown, shark in/out, lashes and slam. Cues135K helpers aq()/crown()/wall(); every effect falls back to the old primitive build if the asset folder is missing. Backup ServerStorage.Cues135K_pre247. Not playtested yet.

- 2026-10-14: VFX 249 for C and G installed in code, waiting on AQ249 FBX import (see Timeline).

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Aquaman.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->
