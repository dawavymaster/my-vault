---
title: "Rig tools - RigEdit Lite Load Character Lite Avatar Setup"
tags: [tools, research, campaign-2026-10-25, plugin, rig, animation, studio]
date: 2026-10-25
---

# Rig tools - RigEdit Lite Load Character Lite Avatar Setup

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Three rig tools:
- **RigEdit Lite** (Arch_Mage) views, creates and edits Motor6D joints. Its listing says it works with the Roblox editor and Moon.
- **Load Character Lite** (AlreadyPro) inserts avatars as rigs. Its listing says this version is **no longer supported** and points to a paid Pro version.
- **Avatar Setup** is Roblox's built-in auto-setup for custom avatars. It was released 2024-12-05; eyebrows and higher-fidelity rigs were added 2026-05-13, and "Assemble Avatar Looks" on 2026-08-27.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [RigEdit Lite (asset 1274343708)](https://create.roblox.com/store/asset/1274343708) | updated 2026-03-28 | 2026-10-25 |
| [Load Character Lite (asset 752585459)](https://create.roblox.com/store/asset/752585459) | updated 2026-08-28; 'no longer supported' | 2026-10-25 |
| [Avatar Setup update](https://devforum.roblox.com/t/4634673) | 2026-05-13 | 2026-10-25 |
| [Assemble Avatar Looks](https://devforum.roblox.com/t/4833850) | 2026-08-27 | 2026-10-25 |

## Maintenance, license and cost
- All free and closed source.
- RigEdit Lite is about 90% positive from 4k votes.
- Clone warning: "RigEdit Lite Pro+" by Velphyx_Elite1 ($4.99) is **not** the original.

## How it plugs into SMASH
1. **RigEdit Lite:** use it to *inspect* (not change) hero Motor6D C0/C1 when diagnosing foot slide, prop welds, or Green Lantern construct attachment points. Record joint values in the hero note before any edit.
2. **Rig changes:** any joint change goes through the `smash-animation` specialist, with a before/after witness, because it affects every existing animation.
3. **Load Character Lite and Avatar Setup:** low value for SMASH's custom R6 heroes; Rig Builder covers dummies.

## Risks
- Editing C0/C1 silently breaks existing animations.
- Unsupported plugin.
- Clones (see [Plugin trust and clones](26%20Plugin%20trust%20-%20paid%20clones%20and%20fake%20anti-backdoor%20scanners.md)).

## Verdict
**pilot** RigEdit Lite in read-only use. **skip** the others.

## Destination witness (prove before adopting)
Open a disposable copy of one hero rig and record every Motor6D C0/C1 with RigEdit. Pass when the values match an `execute_luau` dump of the same joints.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
