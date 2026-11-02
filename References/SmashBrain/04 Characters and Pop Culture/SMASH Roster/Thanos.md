---
title: "Thanos"
tags: [hero, marvel]
aliases: [Thanos]
---
# Thanos

## Identity
- Franchise: Marvel
- Internal id: `Thanos`
- In-game display name: Thanos
- Role/title text: INFINITY TITAN
- Colour: RGB 181, 73, 255
- Duel mode style (DuelCatalog158): Gauntlet pressure and stone control trade mobility for heavy commitments.

## Stats
- Health: 240 (base HP; +100 on 2026-10-11)
- Speed tier: heavy (walk 13, sprint 21, SpeedPolicy135)
- Base punch (M1) damage: 12

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 13, sprint 21.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Power Stone | Gauntlet slam: a 16-stud power-stone detonation for 30 damage, with an outer shock that slows. | 30 | 10 |
| C | Space Stone | Seize a visible target with space energy and drag them into a gauntlet backhand. | see description | 16 |
| V | Time Fracture | A time field freezes every enemy inside for a second, then the moment shatters for 20 damage. | 20 | 19 |
| G | Sixfold Judgment | All six stones orbit you, converge on the target, pull and bind, then detonate for 40 damage. | 40 | 29 |
| RMB | Titan Advance | A deliberate, unstoppable-looking stride that still respects solid obstacles. | see description | 9 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Titan Advance. A deliberate, unstoppable-looking stride that still respects solid obstacles.

## Ultimate
- Name: THE INEVITABLE
- Duration: 36 s
- Damage: 100 at 35 s (impact at 34.6 s)
- Config: UltimateConfig101

**Beats:**
- 0 resolve; 4.2 raises the gauntlet; 6.6 snap anticipation.
- 7.3 snap; 7.8 reality wave.
- 9.2 the enemy dissolves (dust 9.5, gone 14.1).
- 14.2 the crowd dissolves; 16.6 dog walker; 19.4 everyone.
- 21.4 helicopter pilot lost; 24 helicopter impact.
- 25 driverless cars (impact 25.5, T-bone 26.9).
- 28.8 aftermath; 32.8 "inevitable"; 34.6 impact; 35.0 damage; 35.2 fade out.

**Effects:** One sculpted gold GauntletShell, six-prong StoneBezel settings, faceted StoneGem stones, spiked StarBurst flares and snap star, curling StoneTendril snap rays, six WaveArc rings for the reality wave, RealityShell hex shards, AshFlake ash, MetalShard car debris. 9 meshes, 4,362 tris.

**Modules/director:** ThanosDirector106 (calls itself v107), ThanosChoreography106, ThanosFX106, ThanosStage106, ThanosDust107. Filmed on the CrossroadsCity central avenue at 8 PM.

## Skins
- No skins found in the Skin modules.

## Status
- Ultimate: The snap pulse bystanders see is deliberately left untouched in the director. The G1 install notes (undated) say none of the October 2026 rework has been run in Roblox Studio yet. Test with and without the asset folder, on Low quality with Reduced Flashes, and with Destroy called mid-sequence. Textures are procedural images made in Python.
- Other known issues: none recorded in the sources.
- Defined or referenced in: CatalogTuning097, Duel170H_Thanos, ExpansionCatalog089

Related: [Heroes index](INDEX.md), [Marvel heroes](Marvel.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Thanos.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->
