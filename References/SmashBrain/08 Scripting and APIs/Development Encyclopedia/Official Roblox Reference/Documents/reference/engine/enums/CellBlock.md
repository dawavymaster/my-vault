---
title: CellBlock — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CellBlock.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CellBlock.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CellBlock

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CellBlock.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Deprecated enum specifying the geometric block shape of a legacy voxel terrain
cell, used with the removed [Terrain:SetCell()](../classes/Terrain.md) method.


Specifies the geometric shape of a legacy voxel terrain cell, used with the
deprecated [Terrain:SetCell()](../classes/Terrain.md) and [Terrain:SetCells()](../classes/Terrain.md) methods.
Each value corresponds to one of the five reflected block shapes in the old
voxel terrain system. This enum and the methods that consume it are
deprecated; use smooth terrain APIs instead.


**Deprecation Message:** This enum is deprecated. It used to work with `Class.Terrain:SetCell()` - a
function that is no longer supported by the `Class.Terrain` engine.


## Items

### Solid

A legacy voxel cell that is completely filled, occupying the full cell
volume.


**Value:** 0

### VerticalWedge

A legacy voxel cell shaped as a vertical wedge, occupying half of a full
cell's volume.


**Value:** 1

### CornerWedge

A legacy voxel cell shaped as a corner wedge, occupying approximately
one-third of a full cell's volume.


**Value:** 2

### InverseCornerWedge

A legacy voxel cell shaped as an inverse corner wedge, occupying
approximately two-thirds of a full cell's volume.


**Value:** 3

### HorizontalWedge

A legacy voxel cell shaped as a horizontal wedge, occupying half of a full
cell's volume.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
