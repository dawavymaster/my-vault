---
title: "Ragdoll modules - Quenty ragdoll and the BallSocket method"
tags: [tools, research, campaign-2026-10-25, luau, physics, library, ragdoll]
date: 2026-10-25
---

# Ragdoll modules - Quenty ragdoll and the BallSocket method

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
- **`@quenty/ragdoll`** (Nevermore, npm, 15.74.0, MIT) is the best-maintained ragdoll module found.
- **"Perfect R6 Ragdoll"**, the most-recommended DevForum R6 module, is tagged **[DEPRECATED]** and was last updated 2024-06.
- The usual DevForum advice is to do it yourself: replace each Motor6D with a BallSocketConstraint, with limits, while ragdolled.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Quenty/NevermoreEngine (ragdoll package)](https://github.com/Quenty/NevermoreEngine) | @quenty/ragdoll@15.74.0 | 2026-10-25 |
| [Perfect R6 Ragdoll thread](https://devforum.roblox.com/t/2413582) | deprecated | 2026-10-25 |

## Maintenance, license and cost
MIT and free. Nevermore is very active, but it is distributed through **npm**, not Wally.

## How it plugs into SMASH
SMASH today is a Studio-authored place of versioned scripts (for example `CombatAssist088`, `ClockSync150`; see [Code map](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md)), with no Wally/Rojo package tree in production. Any library enters as a **vendored ModuleScript in a disposable place first**, never as a live rewrite.

1. **Owner rule:** knockdown is G-only. Ragdoll is a *presentation* of an approved knockdown, not a new control effect.
2. **Approach:** use the DIY BallSocket method inside the existing knockdown code, with joint limits tuned for rigid R6 so limbs don't spin. Use Quenty's package only as a reference for joint limits and network ownership.
3. **Coordinate** with the `smash-physics` agent on network ownership. The server owns the ragdolled assembly, and recovery restores the Motor6Ds exactly.

## Risks
- Physics jitter.
- Ownership desync.
- Limbs clipping into the floor.
- Failing to restore C0/C1, which breaks later animations.

## Verdict
**pilot** the DIY method, using Quenty as reference. **skip** the deprecated DevForum module.

## Destination witness (prove before adopting)
Knock a test dummy down 20 times in a 2-client test. Pass when the ragdoll looks the same on both clients, recovery restores the Motor6D C0/C1 values exactly (compared by dump), and the next animation plays without offset.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
