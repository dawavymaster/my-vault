---
title: CellMaterial — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CellMaterial.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CellMaterial.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CellMaterial

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CellMaterial.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Material values for individual cells in the deprecated legacy voxel-based
[Terrain](../classes/Terrain.md) engine.


Deprecated. Material values for individual cells in the legacy voxel-based
[Terrain](../classes/Terrain.md) engine. These values were passed to the deprecated
[Terrain:SetCell()](../classes/Terrain.md) and [Terrain:SetCells()](../classes/Terrain.md) methods. When a
legacy place is loaded, the engine converts these cell materials to their
closest equivalents in the modern smooth terrain system. Use [Material](Material.md)
with the current terrain APIs instead.


**Deprecation Message:** This enum is deprecated. It used to work with the legacy `Class.Terrain`
engine to set the material of terrain cells.


## Items

### Empty

Represents an air (unfilled) cell in the legacy voxel terrain; converted
to air in the modern terrain system.


**Value:** 0

### Grass

A green grassy cell material in the legacy voxel terrain, converted to
[Material.Grass](Material.md) in the modern terrain system.


**Value:** 1

### Sand

A sandy cell material in the legacy voxel terrain, converted to
[Material.Sand](Material.md) in the modern terrain system.


**Value:** 2

### Brick

A red brick cell material in the legacy voxel terrain, converted to
[Material.Brick](Material.md) in the modern terrain system.


**Value:** 3

### Granite

A speckled stone cell material in the legacy voxel terrain, converted to
[Material.Slate](Material.md) in the modern terrain system.


**Value:** 4

### Asphalt

A dark paved road cell material in the legacy voxel terrain, converted to
[Material.Asphalt](Material.md) in the modern terrain system.


**Value:** 5

### Iron

A dark metallic cell material in the legacy voxel terrain, converted to
[Material.Concrete](Material.md) in the modern terrain system.


**Value:** 6

### Aluminum

A metallic silver cell material in the legacy voxel terrain, converted to
[Material.Concrete](Material.md) in the modern terrain system.


**Value:** 7

### Gold

A golden metallic cell material in the legacy voxel terrain, converted to
[Material.Concrete](Material.md) in the modern terrain system.


**Value:** 8

### WoodPlank

A flat wooden plank cell material in the legacy voxel terrain, converted
to [Material.WoodPlanks](Material.md) in the modern terrain system.


**Value:** 9

### WoodLog

A round wooden log cell material in the legacy voxel terrain, converted to
[Material.WoodPlanks](Material.md) in the modern terrain system.


**Value:** 10

### Gravel

A loose-stone cell material in the legacy voxel terrain, converted to
[Material.Asphalt](Material.md) in the modern terrain system.


**Value:** 11

### CinderBlock

A rough masonry cell material in the legacy voxel terrain, converted to
[Material.Concrete](Material.md) in the modern terrain system.


**Value:** 12

### MossyStone

A weathered stone cell material in the legacy voxel terrain, converted to
[Material.Pavement](Material.md) in the modern terrain system.


**Value:** 13

### Cement

A gray cement cell material in the legacy voxel terrain, converted to
[Material.Concrete](Material.md) in the modern terrain system.


**Value:** 14

### RedPlastic

A red-tinted cell material in the legacy voxel terrain, converted to
[Material.Sandstone](Material.md) in the modern terrain system.


**Value:** 15

### BluePlastic

A blue-tinted cell material in the legacy voxel terrain, converted to
[Material.Ice](Material.md) in the modern terrain system.


**Value:** 16

### Water

A water-filled cell in the legacy voxel terrain, converted to
[Material.Water](Material.md) in the modern terrain system.


**Value:** 17

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
