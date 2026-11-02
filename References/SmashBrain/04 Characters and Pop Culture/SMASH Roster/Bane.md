---
title: "Bane"
tags: [hero, dc]
aliases: [Bane]
---
# Bane

## Identity
- Franchise: DC
- Internal id: `Bane`
- In-game display name: Bane
- Role/title text: VENOM-FUELED GRAPPLER
- Colour: RGB 119, 234, 92
- Duel mode style (DuelCatalog158): A slow grappler with heavy close hits and short Venom windows.

## Stats
- Health: 240 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 10

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Breakline Haymaker | Rear back and step into a colossal body hook that sends the target flying - hard enough to crack the wall they land against. | see description | 11 |
| C | Grapple Slam | Grab the enemy in front of you, hoist them overhead and slam them into the ground. Missing the grab refunds half the cooldown. | see description | 14 |
| V | Venom Surge | Crank the dial on your wrist: Venom floods your tubes. For 8 seconds you grow larger, hit 20% harder and take 15% less damage. | see description | 18 |
| G | Backbreaker | Catch the enemy in front of you, hoist them across your shoulders, then drop to one knee and break them over it. Missing the catch refunds most of the cooldown. | see description | 28 |
| RMB | Bull Rush | Drop your shoulder and charge 16 studs. The first enemy you meet is tackled to the ground. | see description | 9 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Bull Rush. Drop your shoulder and charge 16 studs. The first enemy you meet is tackled to the ground.

## Ultimate
**Current (2026-10-16): v260 "THE BREAKING" (new, 40 s)**: 100 damage at 32.00 s (Backbreaker). Source: [CONTRACT.md](../../../Blender/Bane260/CONTRACT.md).
- Beats: fist catch/crush 0.8-1.45, stadium 2.6, brawl (absorb hits, body hooks, Breakline Haymaker 8.2, Bull Rush tackle 10.0, Grapple Slam 11.77), Venom Surge 13.25-14.05 (scale 1->1.6, roar), rampage (kick catch, slab rip 19.1 / smash 20.47, throw 22.5, ground pound 24.8), throat grab 26.45, overhead hold 30.4-31.36, knee drop, contact 32.0; venom fade 33.8, shrink 34.0, cover 39.5.
- Modules: BaneChoreography260 / BaneStage260 (Gotham stadium from Bane260Assets.Stadium) / BaneFX260 (Venom tubes+veins welded per body part and scaled, slab, impacts, slams/craters, roar ring) / BaneDirector260 (per-frame scale) + Bane260Data. Config: Bane profile cloned from Deathstroke, retime 40/32; client V132.Bane. Backups *_pre260. QAUlt188 OK; preview checked (stadium, venom rig).

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog134B, Catalog135F, Cues135F, Duel170H12, Motion134B, Motion135F

## v260 non-mesh VFX rework (2026-10-17, on disk, not installed yet)
- `BaneFX260` effects are now particles, beams and lights:
  - tube energy and veins are Beams;
  - contact stars and sparks sit at the real contact points;
  - staggered flat ground rings, outward dust, roar rings and green crack glow;
  - the stadium smoke and sparks are emitters.
- What stays mesh: the harness, the tube shells, debris and the craters. Craters are smaller now (sized for the camera) and are removed at the end of the aftermath shot.
- The Director wash is venom-green and lasts 0.1 s or less.
- The vault has no Bane footage, so substitute references were used: Chromatic Opus (2.25-4.25, 14.4-16.4 s), VFX Pack 3 (23.4-25.4 s), Owner_03 (0-8.3 s) and a JJS VFX clip (4.4-6.2 s).

Related: [Heroes index](INDEX.md), [DC heroes](DC.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Bane.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

- 2026-10-16 fluidity re-author: retime gives body hooks/haymaker 1.5x, surge/roar 1.39x, slab smash 1.35x more screen time (reveal walk, wrist dial, overhead hold compressed); per-hit camera shake replaced by escalating pushes roar < slab < ground pound < Backbreaker; buzz moves -> slow heaves; foe flight tumble 2.25 -> 1.25 turns; torso twist reduced so rigid legs stop splitting; cuts moved off contacts. Bane joint pops 96 -> 2, foe 48 -> 7; planted-foot slides 43 -> 25 frames. Game FX/trauma now escalate too (slam scale roar 1.2 < slab 1.4 < pound 1.7). Remaining: foe front-kick wind-up 46-49 deg, closing walk scrape. Old data ServerStorage.Bane260Data_prefluid.
- 2026-10-17 automated compliance audit (read-only, data level): [Bane260 report](../../14%20Studio%20Production/Workflows/Compliance/reports/Bane260.md) lists every [AUTO] rule with worst values and failure times for the fix pass.

<!-- directed-production-bane-case-20261019 -->
Research: [Historical Bane failure analysis and repair order](../../02%20R6%20Animation/Directed%20Production/Eclipse%20and%20Animation/13%20Historical%20Bane%20failure%20study%20and%20repair%20order.md). This studies the dated audit; it does not assert the current animation remains defective or authorize implementation changes.
