---
title: CellOrientation — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CellOrientation.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CellOrientation.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CellOrientation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CellOrientation.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the corner orientation of a legacy terrain cell, used with the
deprecated [Terrain:SetCell()](../classes/Terrain.md) method.


Deprecated. Specifies the corner from which a legacy terrain cell's block
begins, used with the deprecated [Terrain:SetCell()](../classes/Terrain.md) and
[Terrain:SetCells()](../classes/Terrain.md) methods. When viewed from directly above (downward
vertical perspective), the value identifies which corner of the cell the block
occupies, ordered clockwise starting from the upper-left.


**Deprecation Message:** This enum is deprecated. It used to work with the legacy `Class.Terrain`
engine to set the orientation of terrain cells.


## Items

### NegZ

Upper-left corner orientation when the cell is viewed from directly above.


**Value:** 0

### X

Upper-right corner orientation when the cell is viewed from directly
above.


**Value:** 1

### Z

Lower-right corner orientation when the cell is viewed from directly
above.


**Value:** 2

### NegX

Lower-left corner orientation when the cell is viewed from directly above.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
