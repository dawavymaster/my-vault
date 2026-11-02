---
title: "Archimedes F3X Studio Build Suite and Brushtool"
tags: [tools, research, campaign-2026-10-25, plugin, building, maps, studio]
date: 2026-10-25
---

# Archimedes F3X Studio Build Suite and Brushtool

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
- **Archimedes** (Scriptos, v3.1.9): builds arcs and circles out of parts.
- **Building Tools by F3X** (GigsD4X): a building toolset. The vault already holds the legacy v2.2.0 release file. The current Creator Store build was updated 2026-06-09.
- **Studio Build Suite** (Fractality): move, rotate and resize helpers forked from CmdUtl.
- **Brushtool 2.1** (XAXA): paints and scatters models across surfaces.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Archimedes (144938633)](https://create.roblox.com/store/asset/144938633) | v3.1.9, updated 2024-10-03 | 2026-10-25 |
| [F3X plugin (144950355)](https://create.roblox.com/store/asset/144950355) | updated 2026-06-09 | 2026-10-25 |
| [F3X source](https://github.com/F3XTeam/RBX-Building-Tools) | no licence file; last push 2025-02-19 | 2026-10-25 |
| [Studio Build Suite (260276858)](https://create.roblox.com/store/asset/260276858) | updated 2025-10-14 | 2026-10-25 |
| [Brushtool 2.1 (2268520847)](https://create.roblox.com/store/asset/2268520847) | updated 2026-05-14 | 2026-10-25 |

## Maintenance, license and cost
- All free.
- Clone warning: Archimedes, Brushtool and others have paid "Pro" or "Pro+" clones by other accounts.

## How it plugs into SMASH
1. **Archimedes:** curved arena walls and ring platforms.
2. **Brushtool:** debris, rubble and foliage scatter on maps. Scatter density must pass a `studio-performance-evidence` capture.
3. **F3X:** only as a Studio plugin. **Never** ship the in-game F3X tool, whose Sync API remotes are known exploit targets.
4. **Studio Build Suite:** overlaps with native Studio dragger improvements, so it is optional.

## Risks
- Brushtool can inflate part counts quickly.
- In-game F3X is an exploit surface.
- Clones.

## Verdict
**adopt-candidate** Archimedes and Brushtool (owner-side). **skip** Studio Build Suite. F3X stays plugin-only.

## Destination witness (prove before adopting)
Scatter 50 rubble pieces with Brushtool in a disposable copy of an arena. Pass when the instance count is recorded, and a MicroProfiler capture shows no frame-time regression against the baseline on the same camera path.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
