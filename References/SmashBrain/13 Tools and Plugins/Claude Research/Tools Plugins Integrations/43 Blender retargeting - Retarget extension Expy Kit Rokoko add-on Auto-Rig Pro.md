---
title: "Blender retargeting - Retarget extension Expy Kit Rokoko add-on Auto-Rig Pro"
tags: [tools, research, campaign-2026-10-25, blender, animation, retargeting, addon]
date: 2026-10-25
---

# Blender retargeting - Retarget extension Expy Kit Rokoko add-on Auto-Rig Pro

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Four retargeting options in Blender:
- **Retarget** (KBS-DEV, v5.2.0, "What's New" dated 2026-08-23) is a free extension on the official Blender platform. It does bind-based retargeting with presets for Mixamo, Unreal, VRoid, MMD, Daz and ARP, plus root motion and baking. It is a fork of Expy Kit and AnimAide, and supports **Blender 5.0+ only**.
- **Expy Kit** (pKrime) is the older rig converter. It has no releases.
- **Rokoko Studio Live for Blender** is a free add-on with smart retargeting. Its licence labels are inconsistent (LGPL-3.0 vs MIT), and Blender 5 support is unverified.
- **Auto-Rig Pro:** Lite $25, Full $50. Supports Blender 2.93–5.2. Its Remap tool retargets between rigs with different bone names, but Roblox is not mentioned.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Retarget (KBS-DEV)](https://extensions.blender.org/add-ons/retarget/) | v5.2.0 (2026-08-23) | 2026-10-25 |
| [Expy Kit](https://github.com/pKrime/Expy-Kit) | no releases | 2026-10-25 |
| [Rokoko Studio Live Blender](https://github.com/Rokoko/rokoko-studio-live-blender) | no releases listed | 2026-10-25 |
| [Auto-Rig Pro](https://superhivemarket.com/products/auto-rig-pro) | Lite $25 / Full $50 | 2026-10-25 |

## Maintenance, license and cost
- Retarget: GPL-3.0-or-later, free.
- Auto-Rig Pro: paid, licence stated as "multiple licenses".
- Rokoko add-on: free.

## How it plugs into SMASH
1. **Blender version blocker:** the project's Blender is 4.4, so Retarget would need an owner-approved separate Blender 5.x install. Blender 5.0 also removed the legacy `action.fcurves` API, which may break existing SMASH export scripts in `Blender/SmashProductionToolkit`. Test those first.
2. **Use case:** retarget *reference* motion (mocap or Mixamo) onto an R6 proxy for timing study. Final R6 clips are still authored with purposeful rigid poses in Eclipse.
3. **Don't buy** Auto-Rig Pro unless SMASH adopts R15 or custom deforming rigs.

## Risks
- Blender 5 API breakage.
- Retargeted humanoid motion onto rigid R6 looks mushy.
- Licence confusion on the Rokoko add-on.

## Verdict
**pilot** Retarget, in a separate Blender 5.x install only. **skip** Auto-Rig Pro.

## Destination witness (prove before adopting)
In a separate Blender 5.x install, retarget one Mixamo punch onto an R6 proxy rig. Pass when the SmashProductionToolkit export script still runs, and contact-frame timing matches the source within ±1 frame.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
