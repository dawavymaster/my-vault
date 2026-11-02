---
title: "Hitbox libraries - ShapecastHitbox and RaycastHitboxV4"
tags: [tools, research, campaign-2026-10-25, luau, combat, library, hitbox]
date: 2026-10-25
---

# Hitbox libraries - ShapecastHitbox and RaycastHitboxV4

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
- **ShapecastHitbox** (TeamSwordphin, 0.2.9) builds melee hitboxes by shapecasting along attachment points each frame, which avoids misses at high speed. It calls itself the successor to RaycastHitbox. Its installation docs still say "To do".
- **RaycastHitboxV4** (Swordphin) raycasts along weapon attachments. It is widely used in DevForum combat games and has no releases.
- **MuchachoHitbox** is mentioned on the DevForum, but no primary source was found.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [TeamSwordphin/ShapecastHitbox](https://github.com/TeamSwordphin/ShapecastHitbox) | teamswordphin/shapecasthitbox@0.2.9; push 2025-08-12 | 2026-10-25 |
| [Swordphin/raycastHitboxRbxl](https://github.com/Swordphin/raycastHitboxRbxl) | no releases; push 2024-08-03 | 2026-10-25 |
| [ShapecastHitbox thread](https://devforum.roblox.com/t/3624241) | DevForum | 2026-10-25 |

## Maintenance, license and cost
Both MIT and free. ShapecastHitbox is pre-1.0.

## How it plugs into SMASH
SMASH today is a Studio-authored place of versioned scripts (for example `CombatAssist088`, `ClockSync150`; see [Code map](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md)), with no Wally/Rojo package tree in production. Any library enters as a **vendored ModuleScript in a disposable place first**, never as a live rewrite. SMASH already has server-owned continuous intersection (`CombatAssist088`) and the Spider combat modules.

1. **Do not replace** the existing hit detection.
2. **Use as a comparison.** If tests show missed hits on fast attacks (dashes, Q dash, Flash speed tiers), compare SMASH's sweep against ShapecastHitbox's per-frame shapecast approach on the same recorded motion. Adopt the *technique*, such as swept shapecasts between frames, inside existing code.
3. **Owner rules still apply:** G-only stun and knockdown, and the approved short M1/parry and X/C/V grab limits.

## Risks
- Pre-1.0 API.
- Client-side hit detection is exploitable unless the server validates it.

## Verdict
**pilot** as a technique comparison only. **skip** as a dependency.

## Destination witness (prove before adopting)
Record 50 high-speed dash-strikes against a dummy in a disposable place. Log hits from the current system and from a ShapecastHitbox shadow detector. Pass when the miss counts are compared, and any gap is reproduced at a known frame.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
