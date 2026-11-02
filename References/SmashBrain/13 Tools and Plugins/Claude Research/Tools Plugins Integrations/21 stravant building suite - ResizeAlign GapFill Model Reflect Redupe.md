---
title: "stravant building suite - ResizeAlign GapFill Model Reflect Redupe"
tags: [tools, research, campaign-2026-10-25, plugin, building, maps, studio]
date: 2026-10-25
---

# stravant building suite - ResizeAlign GapFill Model Reflect Redupe

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Four free building plugins by stravant, all actively maintained in 2026:
- **ResizeAlign:** resizes two parts so their faces meet. The 2026 update adds a Rounded Join mode.
- **GapFill & Extrude:** fills the gap between two edges; clicking the same edge twice extrudes it.
- **Model Reflect:** mirrors models across a plane. It does not support MeshParts.
- **Redupe:** pattern or array duplication with drag handles, similar to Blender's array modifier. Its listing says it is open source.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [ResizeAlign (165534573)](https://create.roblox.com/store/asset/165534573) | updated 2026-07-02 | 2026-10-25 |
| [GapFill & Extrude (165687726)](https://create.roblox.com/store/asset/165687726) | updated 2026-02-16 | 2026-10-25 |
| [Model Reflect (217792838)](https://create.roblox.com/store/asset/217792838) | updated 2026-01-24 | 2026-10-25 |
| [Redupe (73064993918325)](https://create.roblox.com/store/asset/73064993918325) | updated 2026-02-02 | 2026-10-25 |

## Maintenance, license and cost
- Free, by a well-known former Roblox engineer, and no HTTP permission needed.
- Closed source except Redupe, whose repo URL and licence are unverified.

## How it plugs into SMASH
1. **Map work:** in the [Metropolis Crossroads](../../../06%20Maps%20and%20Worlds/SMASH%20Maps/INDEX.md) and Hall of Justice lobby work queue, Redupe handles railings, windows and pillars, and ResizeAlign/GapFill close seams on blockouts produced by `scene-architect` or `map_create_blockout`.
2. **How Claude uses them:** these are manual tools that the owner clicks. Claude cannot drive plugin UIs through MCP, so it would only drive them through computer-use with owner consent. Claude's equivalent is `mass_duplicate` or `execute_luau`. Main value: the owner's own touch-ups.

## Risks
Low risk. Install only the exact asset ids above; see [Plugin trust and clones](26%20Plugin%20trust%20-%20paid%20clones%20and%20fake%20anti-backdoor%20scanners.md).

## Verdict
**adopt-candidate** (owner-side building tools).

## Destination witness (prove before adopting)
Install Redupe by asset id and make a 10-pillar colonnade in a disposable place. Pass when spacing is exact (verify with `mass_get_property` on Position) and undo removes it cleanly.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
