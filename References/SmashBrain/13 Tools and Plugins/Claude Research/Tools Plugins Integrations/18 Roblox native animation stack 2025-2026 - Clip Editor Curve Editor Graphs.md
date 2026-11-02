---
title: "Roblox native animation stack 2025-2026 - Clip Editor Curve Editor Graphs"
tags: [tools, research, campaign-2026-10-25, roblox, animation, builtin]
date: 2026-10-25
---

# Roblox native animation stack 2025-2026 - Clip Editor Curve Editor Graphs

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Roblox's built-in animation tools changed substantially in 2025–2026:
- **Animation Clip Editor update (2025-09-24).** Studio previews now play the same as in-game. Ease In/Out was fixed for "Cubic V2" curves, and 180° rotations display correctly.
- **Clip Editor full release (2026-01-15).** Imports FBX and glTF. Clips save to `ServerStorage/RBX_ANIMSAVES`.
- **Animation import improvements (2026-08-04).** Adds rig scale, rest-pose source, rig type and track selection.
- **Adaptive Animation (2026-04-29)** and **Animation Graphs (2026-07-15).**
- **State Machines and Luau Expressions for graphs (Studio beta, 2026-10-08).**
- **Curve Editor:** opening it converts quaternion rotation tracks to Euler, and this **cannot be undone**. That point comes from a search summary of the docs.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Clip Editor update](https://devforum.roblox.com/t/3956668) | 2025-09-24 | 2026-10-25 |
| [Clip Editor full release](https://devforum.roblox.com/t/4260501) | 2026-01-15 | 2026-10-25 |
| [Animation import improvements](https://devforum.roblox.com/t/4775593) | 2026-08-04 | 2026-10-25 |
| [Animation Graphs full release](https://devforum.roblox.com/t/4739840) | 2026-07-15 | 2026-10-25 |
| [Graph state machines beta](https://devforum.roblox.com/t/4921939) | 2026-10-08 | 2026-10-25 |
| [Curve Editor docs](https://create.roblox.com/docs/animation/curve-editor) | docs | 2026-10-25 |

## Maintenance, license and cost
Free and built in, maintained by Roblox.

## How it plugs into SMASH
1. **Diagnose twitches:** when an Eclipse-exported clip twitches, open a **copy** in the native Clip Editor. The preview now matches in-game playback, so it is a neutral playback witness. Never open the original in the Curve Editor, because of the irreversible Euler conversion.
2. **Blender import:** the new FBX/glTF importer options (rig scale, rest pose) can replace hand-fixing scale in the transfer witness. See [Blender exchange](../../Plugin%20Training/Blender%20exchange%20and%20source%20limits.md).
3. **Animation Graphs and state machines:** relevant for locomotion blending, but approved locomotion (BZ1 Movement Pack 322) must be preserved. Evaluate in a disposable place only and do not migrate.

## Risks
- The irreversible quaternion-to-Euler conversion.
- Beta features changing.
- Accidentally overwriting approved locomotion.

## Verdict
**adopt-candidate** as a playback witness. **pilot** Animation Graphs in isolation.

## Destination witness (prove before adopting)
Import one Eclipse-exported attack into a disposable place. Play it in the Clip Editor preview and in a live playtest, both captured at normal speed. Pass when the frame-stepped poses match at the contact frames.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
