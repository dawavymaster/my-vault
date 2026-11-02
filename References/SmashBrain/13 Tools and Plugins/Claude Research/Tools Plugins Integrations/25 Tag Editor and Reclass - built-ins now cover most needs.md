---
title: "Tag Editor and Reclass - built-ins now cover most needs"
tags: [tools, research, campaign-2026-10-25, plugin, studio, builtin]
date: 2026-10-25
---

# Tag Editor and Reclass - built-ins now cover most needs

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
- **Tag Editor** (tiffany352, store asset 948084095): frozen since 2022. Roblox shipped a built-in Tag Editor in November 2022 that shares code with it, and the Properties window now edits tags directly. A 2026-09-04 bug report says the built-in editor's rendering is broken.
- **Reclass** (Elttob): changes an instance's class while keeping its properties.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Tag Editor (948084095)](https://create.roblox.com/store/asset/948084095) | updated 2022-08-24 | 2026-10-25 |
| [Built-in Tag Editor announcement](https://devforum.roblox.com/t/2055202) | 2022-11 | 2026-10-25 |
| [Built-in tag editor rendering bug](https://devforum.roblox.com/t/4848994) | 2026-09-04 | 2026-10-25 |
| [Reclass classic (2867765019)](https://create.roblox.com/store/asset/2867765019) | updated 2025-09-01 | 2026-10-25 |

## Maintenance, license and cost
- All free.
- Clone warning: "Tag Editor Pro+" and "Reclass Classic Pro+" by VeltraxisStudio are clones.

## How it plugs into SMASH
1. **Claude:** has `add_tag`, `get_tagged` and `remove_tag` through robloxstudio-mcp, which covers CollectionService work in [architecture](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/INDEX.md) patterns.
2. **Owner:** uses the Properties tag field.
3. **Reclass:** occasionally useful, for example converting a Part to a MeshPart placeholder. Claude can do the same with `execute_luau` by copying properties.

## Risks
Clones only.

## Verdict
**skip** (built-ins and MCP tools cover it).

## Destination witness (prove before adopting)
None needed. If Reclass is ever used, convert one disposable part and diff its properties with `compare_instances`.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
