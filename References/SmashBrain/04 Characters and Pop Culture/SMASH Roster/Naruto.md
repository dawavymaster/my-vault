---
title: "Naruto"
tags: [hero, anime]
aliases: [Naruto]
---
# Naruto

## Identity
- Franchise: Naruto
- Internal id: `Naruto`
- In-game display name: NARUTO
- Role/title text: SHADOW CLONE RUSHDOWN (from DuelCatalog158)
- Colour: RGB 123, 219, 255
- Duel mode style (DuelCatalog158): Rasengan commits forward; clones and substitution vary the timing.

## Stats
- Health: 205 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: unknown

## Movement
- Flight: no flight toggle in the catalog (legacy hero; unknown).
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Rasengan | unknown | unknown | 12 |
| C | Shadow Clones | unknown | unknown | 17 |
| V | Substitution | unknown | unknown | 22 |
| G | Rasenshuriken | unknown | unknown | 28 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

Duel mode kit (DuelCatalog158, 2D duel mode; damage is on the duel health scale, not the arena scale):

| Key | Move | Description | Duel damage | Duel cooldown (s) |
|---|---|---|---|---|
| X | Rasengan | Advance 14 studs through the lane and strike once for 98 total damage. A miss leaves recovery. | 98 | 7 |
| C | Shadow Clones | Call 4 short-lived strikes within 19 studs for 96 total damage. Each arrives on a fixed, readable beat. | 96 | 9 |
| V | Substitution | Read an incoming hit during a 0.5-second window and answer for 81 damage. Waiting it out punishes the recovery. Answers close and ranged attacks. | 81 | 10 |
| G | Rasen Shuriken | Fire 3 lane projectiles for 180 total damage. 30-stud reach; jump or guard the approach. | 180 | 21 |
| Q | Body Flicker | Warp up to 13 studs along the lane. Reposition without damage immunity. | 0 | 6 |

## Special
- Special key move: unknown (legacy hero, not in the shared catalog).

## Ultimate
- Name: SHADOW CLONE: SPIRAL ONSLAUGHT
- Duration: 34 s
- Damage: 100 at 21.5 s (impact at 21.5 s)
- Config: UltimateConfig101

**Beats:**
- 0.00 hand seal, whirl of leaves; 1.40 river gorge at sunset; 3.30 standoff.
- 5.00 fight starts (its own 18 s timeline, stretched): clones from smoke about 6.35, combination about 8.10, aerial relay about 10.35.
- Then spiral build, chakra and fox reveal, dash and release (exact screen times unknown); damage at 21.5.
- 25.95 the fox spirit gathers again, raised fist.
- 31.20 leaves again; 31.8 back in the arena.

**Effects:** Rasengan with two spiral shells and comet arcs, wind-blade pressure cone, shock rings, ground dust ring, lumpy smoke and dust, 10 gold cloak tendrils, rock chunks. The Tailed Beast Bomb was skipped. 14 objects, 27,956 tris.

**Modules/director:** NarutoDirector132, NarutoChoreography132, NarutoFX132, NarutoSet132, CineSet132, FoxSpirit132, CineRig122, CinematicMath101.

## Skins
- Six Paths Sage (Mythic, 1500 price): Sculpted golden chakra coat, sage markings, textured hair and a halo of truth-seeking orbs. Source: Skin133.
- Sage Mode Naruto (Legendary, 1200 price): Sculpted sage coat, forehead protector and orange-black shinobi uniform. Source: Skin134.

## Status
- Ultimate: Selene shows 1 pre-existing error (if_same_then_else). A full smoke burst is about 32 puffs of about 5k tris each; mobile performance unchecked. The G4 install notes (undated) say none of the October 2026 rework has been run in Roblox Studio yet. First-playtest checks: mesh orientation (assumes -Z forward, Y up), a texture on an opaque MeshPart overrides its Color, ForceField brightness may need tuning, and a client without the asset folder plays the original effects.
- Legacy hero: kit comes from CopyCatalog133 and its own server script, not from HeroCatalog084, so descriptions, role text and per-move damage are unknown here.
- Other known issues: none recorded in the sources.
- Defined or referenced in: CopyCatalog133, Duel170H_Naruto

Related: [Heroes index](INDEX.md), [Anime heroes](Anime.md)


## Research session 7 — 2026-10-15

[Naruto contact chains and clone staging](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Naruto%20contact%20chains%20and%20clone%20staging.md) adds 48 distinct inspected timestamp samples and original production guidance. Crunchyroll Naruto/Sasuke anime clip, upload metadata and visible watermark agree. First sampled review of an existing download; not a complete episode review or evidence that Sasuke is in the SMASH roster. Research only; no live game changes. Approved locomotion/UI and G-only stun/knockdown remain authoritative over conflicting older descriptions. The documented 34-second ultimate and 21.5-second damage event remain the baseline; no Sasuke roster entry was inferred from the reference.

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Naruto.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->
