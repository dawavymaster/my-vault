---
title: WaterForce — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/WaterForce.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WaterForce.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WaterForce

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WaterForce.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The WaterForce Enum is used to work with [Terrain](../classes/Terrain.md) water cells.


The WaterForce Enum is used to work with [Terrain](../classes/Terrain.md) water cells.


**Deprecation Message:** This item is deprecated. Do not use it for new work. Please see
`Class.Terrain` for a list of current function, events, and properties.


## Items

### None

No flow force on a legacy voxel terrain water cell; the water is still.


**Value:** 0

### Small

A low flow force level of a legacy voxel terrain water cell.


**Value:** 1

### Medium

A moderate flow force level of a legacy voxel terrain water cell, between
[WaterForce.Small](WaterForce.md) and [WaterForce.Strong](WaterForce.md).


**Value:** 2

### Strong

A high flow force level of a legacy voxel terrain water cell, one step
below [WaterForce.Max](WaterForce.md).


**Value:** 3

### Max

The maximum flow force level of a legacy voxel terrain water cell.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
