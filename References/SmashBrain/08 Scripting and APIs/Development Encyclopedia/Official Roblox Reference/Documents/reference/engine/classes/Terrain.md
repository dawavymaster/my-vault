---
title: Terrain — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Terrain.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Terrain.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Terrain

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Terrain.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

`Terrain` lets you to create dynamically morphable environments.


The `Terrain` class lets you create dynamically morphable environments. It is
based on a 4&times;4&times;4 grid of cells, where each cell has a number
between `0` and `1` representing how much the geometry should occupy the cell,
and the material of the cell. The occupancy determines how the cell will morph
together with surrounding cells, and the result is the illusion of having no
grid constraint.

For more information, see [Terrain](../../../parts/terrain.md).


**Inherits:** [BasePart](BasePart.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### Terrain.Decoration

Enables or disables terrain decoration.


Currently enables or disables animated grass on the
[Grass](../enums/Material.md) terrain material, although future
modifications of this property may control additional decorative features.


**Type:** boolean

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Terrain.GrassLength

Specifies the length of animated grass.


Specifies the length of animated grass on the [Grass](../enums/Material.md)
terrain material, assuming [Decoration](Terrain.md) is
enabled. Valid values are between `0.1` and `1`.


**Type:** float

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Terrain.IsSmooth

Returns `true` if the game is using the smooth terrain system.


Returns `true` if the game is using the smooth terrain system.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated", "Deprecated"]

**Deprecation Message:** The legacy terrain engine has been removed, so this property will always
be `true`.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Environment"]

### Terrain.MaterialColors

Represents the editor for the **Material Color** feature and cannot be
edited by scripts.


`MaterialColors` represents the editor for the **Material Color** feature
and cannot be edited by scripts.

To get the color of a material, use [Terrain:GetMaterialColor()](Terrain.md). To
set the color of a material, use [Terrain:SetMaterialColor()](Terrain.md).


**Type:** BinaryString

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Terrain.MaxExtents

Displays the boundaries of the largest possible editable region.


Displays the boundaries of the largest possible editable region as a
[Region3int16](../datatypes/Region3int16.md). The returned value spans from
`(-32000, -32000, -32000)` to `(32000, 32000, 32000)` in cell coordinates,
where each cell is 4 studs wide. This corresponds to a world-space volume
of -128,000 to 128,000 studs on each axis. The property is read-only.


**Type:** Region3int16

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Environment"]

### Terrain.WaterColor

The tint of `Terrain` water.


The tint color applied to `Terrain` water. This [Color3](../datatypes/Color3.md) value is
blended with the water's base appearance to shift its overall hue. The
default value is `[0.05, 0.33, 0.36]` (a dark teal).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Terrain.WaterReflectance

Controls how opaque `Terrain` water reflections are.


Controls how opaque the reflections on `Terrain` water are, on a scale of
`0` (no reflections) to `1` (fully opaque reflections). The default value
is `1`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Terrain.WaterTransparency

The transparency of `Terrain` water.


The transparency of `Terrain` water, on a scale of `0` (fully opaque) to
`1` (fully transparent). The default value is `0.3`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Terrain.WaterWaveSize

Sets the maximum height of `Terrain` water waves in studs.


Sets the maximum height of `Terrain` water waves in studs. This is
currently constrained to between `0` and `1`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Terrain.WaterWaveSpeed

Sets how many times `Terrain` water waves will move up and down per
minute.


Sets how many times `Terrain` water waves will move up and down per
minute. This is currently constrained to between `0` and `100`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

## Methods

### Terrain:AutowedgeCell

Obsolete function which no longer does anything.


Obsolete function which no longer does anything.


**Parameters**

- x (`int`): The X coordinate of the terrain cell.


- y (`int`): The Y coordinate of the terrain cell.


- z (`int`): The Z coordinate of the terrain cell.


**Returns**

- result (`boolean`): Always returns `true`; the function no longer performs any operation.


**Tags:** ["Deprecated"]

**Deprecation Message:** This item is a deprecated function of a legacy `Class.Terrain` engine that
has been removed. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:AutowedgeCells

Obsolete function which no longer does anything.


Obsolete function which no longer does anything. It was part of the legacy
terrain engine that has since been removed, so calling it on a region has
no effect.


**Parameters**

- region (`Region3int16`): The [Region3int16](../datatypes/Region3int16.md) specifying the region of terrain cells to
process.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This item is a deprecated function of a legacy `Class.Terrain` engine that
has been removed. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:CellCenterToWorld

Returns the world position of the center of the terrain cell.


Returns the world position of the center of the terrain cell at grid
coordinates `(x, y, z)`. Each terrain cell is 4&times;4&times;4 studs, so
this method returns the position of the lower-left-forward corner of the
cell plus an offset of `(2, 2, 2)` studs.


**Parameters**

- x (`int`): The X coordinate of the terrain cell in grid space.


- y (`int`): The Y coordinate of the terrain cell in grid space.


- z (`int`): The Z coordinate of the terrain cell in grid space.


**Returns**

- result (`Vector3`): The world-space [Vector3](../datatypes/Vector3.md) position at the center of the
specified cell.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:CellCornerToWorld

Returns the position of the lower-left-forward corner of the grid cell.


Returns the world position of the lower-left-forward corner of the terrain
cell at grid coordinates `(x, y, z)`. Each terrain cell is
4&times;4&times;4 studs, so the corner position is
`(x * 4, y * 4, z * 4)`.


**Parameters**

- x (`int`): The X coordinate of the terrain cell in grid space.


- y (`int`): The Y coordinate of the terrain cell in grid space.


- z (`int`): The Z coordinate of the terrain cell in grid space.


**Returns**

- result (`Vector3`): The world-space [Vector3](../datatypes/Vector3.md) position of the lower-left-forward
corner of the specified cell.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:Clear

Clears all terrain.


Clears the entire terrain, removing all material and occupancy data from
every voxel. After calling this method, the `Terrain` object contains no
geometry until new terrain is written via methods such as
[FillBlock()](Terrain.md) or
[WriteVoxels()](Terrain.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:ConvertToSmooth

Transforms the legacy terrain engine into the new terrain engine.


Transforms the legacy terrain engine into the new terrain engine. All
places now automatically use the new terrain engine, so this method is
obsolete.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** Since all places now automatically use the new terrain engine, this method
is obsolete.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:CopyRegion

Stores a chunk of terrain into a [TerrainRegion](TerrainRegion.md) object so it can be
loaded back later.


Stores a chunk of terrain into a [TerrainRegion](TerrainRegion.md) object so it can be
loaded back later. Note that [TerrainRegion](TerrainRegion.md) data does not replicate
between server and client.


**Code Samples:** ["Terrain-CopyRegion1"]

**Parameters**

- region (`Region3int16`): The [Region3int16](../datatypes/Region3int16.md) defining the area of terrain to copy, in
cell coordinates.


**Returns**

- result (`TerrainRegion`): A [TerrainRegion](TerrainRegion.md) containing the copied voxel data from the
specified region.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:CountCells

Returns the number of non-empty cells in the terrain.


Returns the approximate number of non-empty cells in the terrain. A cell
is considered non-empty when it has a material other than Air and an
occupancy greater than zero. This count is an approximation and can be
used to quickly gauge how much terrain geometry exists in the place.


**Returns**

- result (`int`): The approximate number of non-empty terrain cells.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:FillBall

Fills a ball of smooth terrain in a given space.


Fills a spherical volume of smooth terrain centered at `center` with the
given `radius` (in studs) and [Material](../enums/Material.md). Voxels within the sphere
are set to full occupancy with the specified material. Existing terrain
inside the sphere is overwritten.


**Parameters**

- center (`Vector3`): The position of the center of the terrain ball.


- radius (`float`): The radius in studs of the terrain ball.


- material (`Material`): The [Material](../enums/Material.md) of the terrain ball.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:FillBlock

Fills a block of smooth terrain with a given location, rotation, size, and
material.


Fills an oriented rectangular volume of smooth terrain at the position and
rotation specified by `cframe`, with the dimensions given by `size` (in
studs), using the specified [Material](../enums/Material.md). Because the block is oriented
by a [CFrame](../datatypes/CFrame.md), it can be rotated to any angle. Existing terrain
inside the volume is overwritten.


**Parameters**

- cframe (`CFrame`): The position and orientation of the terrain block.


- size (`Vector3`): The size in studs of the square block (both the height and width).


- material (`Material`): The [Material](../enums/Material.md) of the terrain block.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:FillCylinder

Fills a cylinder of smooth terrain in a given space.


Fills a cylinder of smooth terrain in a given space. The space is defined
using a [CFrame](../datatypes/CFrame.md), height, and radius.


**Parameters**

- cframe (`CFrame`): The position and orientation of the terrain cylinder.


- height (`float`): The height in studs of the terrain cylinder.


- radius (`float`): The radius in studs of the terrain cylinder.


- material (`Material`): The [Material](../enums/Material.md) of the terrain cylinder.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:FillRegion

Fills a [Region3](../datatypes/Region3.md) space with smooth terrain.


Fills an axis-aligned [Region3](../datatypes/Region3.md) volume of smooth terrain with the
specified [Material](../enums/Material.md) at full occupancy. The `resolution` parameter
must be exactly `4`. The region must be aligned to the voxel grid; use
[Region3:ExpandToGrid()](../datatypes/Region3.md) to align a region before calling.


**Parameters**

- region (`Region3`): The [Region3](../datatypes/Region3.md) to fill, which must be aligned to the voxel
grid.


- resolution (`float`): The voxel resolution; must be exactly `4`.


- material (`Material`): The [Material](../enums/Material.md) to fill the region with.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:FillWedge

Fills a wedge-shaped volume of terrain with the given [Material](../enums/Material.md).


This method fills a wedge-shaped volume of [Terrain](Terrain.md) with the given
[Material](../enums/Material.md) and the area's [CFrame](../datatypes/CFrame.md) and size. The orientation
of the wedge is the same as an equivalent [WedgePart](WedgePart.md).


**Parameters**

- cframe (`CFrame`): The position and orientation of the wedge to fill.


- size (`Vector3`): The size of the wedge to fill.


- material (`Material`): The material with which the wedge will be filled.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:GetCell

Returns the closest cell material from the legacy terrain engine that
matches the smooth terrain voxel specified.


Returns the closest cell material from the legacy terrain engine that
matches the smooth terrain voxel specified.


**Parameters**

- x (`int`): The X coordinate of the terrain cell.


- y (`int`): The Y coordinate of the terrain cell.


- z (`int`): The Z coordinate of the terrain cell.


**Returns**

- result (`Tuple`): A tuple containing the legacy cell material, block type, and
orientation of the specified cell.


**Tags:** ["Deprecated"]

**Deprecation Message:** This item is a deprecated function of a legacy `Class.Terrain` engine that
has been removed. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:GetMaterialColor

Returns current terrain material color for specified terrain material.


Returns the current [Color3](../datatypes/Color3.md) color for the specified terrain
[Material](../enums/Material.md). This color represents the tint applied to the material's
base texture. Passing [Air](../enums/Material.md) or [Water](../enums/Material.md) throws
an error because those materials do not support custom colors.


**Parameters**

- material (`Material`): The [Material](../enums/Material.md) whose terrain color to retrieve.


**Returns**

- result (`Color3`): The [Color3](../datatypes/Color3.md) representing the current color tint of the
specified material.


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Environment"]

### Terrain:GetWaterCell

Returns `true` if the cell is a water cell.


Returns `true` if the cell is a water cell.


**Parameters**

- x (`int`): The X coordinate of the terrain cell.


- y (`int`): The Y coordinate of the terrain cell.


- z (`int`): The Z coordinate of the terrain cell.


**Returns**

- result (`Tuple`): A tuple containing whether the cell has water, the water force, and
the water direction.


**Tags:** ["Deprecated"]

**Deprecation Message:** This item is a deprecated function of a legacy `Class.Terrain` engine that
has been removed. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:PasteRegion

Applies a chunk of terrain to the `Terrain` object.


Applies a chunk of terrain to the `Terrain` object. Note that
[TerrainRegion](TerrainRegion.md) data does not replicate between server and client.


**Code Samples:** ["Terrain-PasteRegion1"]

**Parameters**

- region (`TerrainRegion`): The [TerrainRegion](TerrainRegion.md) to paste, previously obtained from
[Terrain:CopyRegion()](Terrain.md).


- corner (`Vector3int16`): The [Vector3int16](../datatypes/Vector3int16.md) cell coordinate at which to place the
lower-left-forward corner of the region.


- pasteEmptyCells (`boolean`): Whether to overwrite existing terrain with empty (air) cells from the
region.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:ReadVoxelChannels

Returns a region of terrain voxel data in table format based on the
channel names.


Returns voxel data from a region of terrain, separated by channel. Unlike
[ReadVoxels()](Terrain.md), this method lets you specify
exactly which channels to read (`SolidMaterial`, `SolidOccupancy`, and/or
`LiquidOccupancy`), and returns a dictionary keyed by channel ID. The
`region` must be aligned to the voxel grid, `resolution` must be `4`, and
the region cannot exceed 4,194,304 voxels.


**Code Samples:** ["terrain-readvoxelchannels-code-example"]

**Parameters**

- region (`Region3`): Target region to read from. Must be aligned to the voxel grid. Will
throw an error if region is too large; limit is currently 4194304
voxels&sup3;.


- resolution (`float`): Voxel resolution. Must be 4.


- channelIds (`Array`): Array of channel IDs (strings) that need to be accessed from the voxel
data. Each channel ID represents a type of data that's stored in
voxel. Current supported IDs are
`{"SolidMaterial", "SolidOccupancy", "LiquidOccupancy"}`.


**Returns**

- result (`Dictionary`): Returns voxel data as a dictionary based on the `channelIds` input.
Keys represent each channel ID with their respective value as an array
of 3D data.

- `SolidMaterial` — The [Material](../enums/Material.md) material of the voxel. Note
  that [Water](../enums/Material.md) is not supported anymore; instead, a
  voxel that contains water will have a value of `LiquidOccupancy`.
- `SolidOccupancy` — The occupancy of the voxel's material as
  specified in the `SolidMaterial` channel. This is a value between 0
  (empty) and 1 (full).
- `LiquidOccupancy` — Specifies the occupancy of the
  [Water](../enums/Material.md) material in a voxel as a value between 0 (no
  water) and 1 (full of water). If the `SolidOccupancy` is 1 and the
  `SolidMaterial` is not [Air](../enums/Material.md), this will be 0.

The dictionary also contains a `Size` key with a value representing
the 3D array size of each channel data.


**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Environment"]

### Terrain:ReadVoxels

Returns a certain region of smooth terrain in table format.


Returns the voxel data for a region of smooth terrain as two 3D arrays:
`materials` (an array of [Material](../enums/Material.md) values) and `occupancies` (an
array of numbers between `0` and `1`). The `region` must be aligned to the
voxel grid, `resolution` must be `4`, and the region cannot exceed
4,194,304 voxels. For more granular channel control, see
[ReadVoxelChannels()](Terrain.md).


**Code Samples:** ["terrain-readvoxels-code-example"]

**Parameters**

- region (`Region3`): Target region to read from. Must be aligned to the voxel grid. Will
throw an error if region is too large. The limit is currently 4194304
voxels&sup3;.


- resolution (`float`): Voxel resolution. Must be `4`.


**Returns**

- result (`Tuple`): Returns raw voxel data as two 3D arrays.

- `materials` - 3D array of [Material](../enums/Material.md) from the target area. Also
  contains a Size field, equal to the dimensions of the nested arrays.
- `occupancies` - 3D array of occupancy values from the target area.
  Also contains a Size field, equal to the dimensions of the nested
  arrays.


**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Environment"]

### Terrain:ReplaceMaterial

Replaces the terrain of a material within a region with another material.


ReplaceMaterial replaces terrain of a certain [Material](../enums/Material.md) within a
[Region3](../datatypes/Region3.md) with another material. Essentially, it is a
find-and-replace operation on [Terrain](Terrain.md) materials.

When calling this method, the `resolution` parameter must be exactly `4`.
Additionally, `region` must be aligned to the terrain materials grid, such
that the components of the region's minimum and maximum points must be
divisible by `4`. Use [Region3:ExpandToGrid()](../datatypes/Region3.md) to make a region
compatible with this function.


**Code Samples:** ["terrain-replacematerial"]

**Parameters**

- region (`Region3`): The region in which the replacement operation will occur.


- resolution (`float`): The resolution at which the replacement operation will take place; at
the moment this must be exactly `4`.


- sourceMaterial (`Material`): The old material that shall be replaced.


- targetMaterial (`Material`): The new material.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:SetCell

Sets the occupancy and material of a specific terrain voxel.


Sets the occupancy of the specified terrain voxel to `1` and sets its
material to the closest smooth terrain material that matches the cell
material.


**Parameters**

- x (`int`): The X coordinate of the terrain cell.


- y (`int`): The Y coordinate of the terrain cell.


- z (`int`): The Z coordinate of the terrain cell.


- material (`CellMaterial`): The [CellMaterial](../enums/CellMaterial.md) to set for the cell.


- block (`CellBlock`): The [CellBlock](../enums/CellBlock.md) shape type for the cell.


- orientation (`CellOrientation`): The [CellOrientation](../enums/CellOrientation.md) rotation for the cell.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This item is a deprecated function of a legacy `Class.Terrain` engine that
has been removed. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:SetCells

Sets the occupancy and material of all terrain voxels in a specific
region.


Sets the occupancy of all terrain voxels in the specified region to `1`
and sets their materials to the closest smooth terrain material that
matches the cell material.


**Parameters**

- region (`Region3int16`): The [Region3int16](../datatypes/Region3int16.md) specifying the area of terrain cells to
set.


- material (`CellMaterial`): The [CellMaterial](../enums/CellMaterial.md) to apply to all cells in the region.


- block (`CellBlock`): The [CellBlock](../enums/CellBlock.md) shape type to apply to all cells in the region.


- orientation (`CellOrientation`): The [CellOrientation](../enums/CellOrientation.md) rotation to apply to all cells in the
region.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This item is a deprecated function of a legacy `Class.Terrain` engine that
has been removed. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:SetMaterialColor

Sets current terrain material color for specified terrain material.


Sets current terrain material color for specified terrain material.
Terrain material will shift its base color toward specified color.


**Parameters**

- material (`Material`): The [Material](../enums/Material.md) whose terrain color to change.


- value (`Color3`): The [Color3](../datatypes/Color3.md) to apply as the new color tint for the material.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:SetWaterCell

Sets the specified terrain voxel's material to water and sets its
occupancy to `1`.


Sets the specified terrain voxel's material to water and sets its
occupancy to `1`.


**Parameters**

- x (`int`): The X coordinate of the terrain cell.


- y (`int`): The Y coordinate of the terrain cell.


- z (`int`): The Z coordinate of the terrain cell.


- force (`WaterForce`): The [WaterForce](../enums/WaterForce.md) value representing the water force in the cell.


- direction (`WaterDirection`): The [WaterDirection](../enums/WaterDirection.md) value representing the water flow direction.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This item is a deprecated function of a legacy `Class.Terrain` engine that
has been removed. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:WorldToCell

Returns the grid cell location that contains the position point.


Returns the grid cell location that contains the point `position`.


**Parameters**

- position (`Vector3`): The world-space [Vector3](../datatypes/Vector3.md) to convert to a cell coordinate.


**Returns**

- result (`Vector3`): A [Vector3](../datatypes/Vector3.md) representing the grid cell coordinates containing
the given position.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:WorldToCellPreferEmpty

Returns the grid cell location that contains the position point,
preferring empty grid cells when position is on a grid edge.


Returns the grid cell location that contains the point `position`,
preferring empty grid cells when position is on a grid edge.


**Parameters**

- position (`Vector3`): The world-space [Vector3](../datatypes/Vector3.md) to convert to a cell coordinate.


**Returns**

- result (`Vector3`): A [Vector3](../datatypes/Vector3.md) representing the grid cell coordinates, biased
toward an empty (air) neighbor when the position lies on a cell
boundary.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:WorldToCellPreferSolid

Returns the grid cell location that contains the point position,
preferring non-empty grid cells when position is on a grid edge.


Returns the grid cell location that contains the point position,
preferring non-empty grid cells when position is on a grid edge.


**Parameters**

- position (`Vector3`): The world-space [Vector3](../datatypes/Vector3.md) to convert to a cell coordinate.


**Returns**

- result (`Vector3`): A [Vector3](../datatypes/Vector3.md) representing the grid cell coordinates, biased
toward a non-empty (solid) neighbor when the position lies on a cell
boundary.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:WriteVoxelChannels

Sets a region of terrain using a dictionary of voxel channel data.


Sets a region of terrain using a dictionary of per-channel voxel data, the
inverse of [ReadVoxelChannels()](Terrain.md). The
`channels` dictionary maps channel ID strings (`SolidMaterial`,
`SolidOccupancy`, and/or `LiquidOccupancy`) to their respective 3D data
arrays. You may write one or more channels in a single call. The `region`
must be aligned to the voxel grid, `resolution` must be `4`, and the
region cannot exceed 4,194,304 voxels.


**Code Samples:** ["terrain-writevoxelchannels-example"]

**Parameters**

- region (`Region3`): Target region to write to. Must be aligned to the voxel grid. Will
throw an error if region is too large; limit is currently 4194304
voxels&sup3;.


- resolution (`float`): Voxel resolution. Must be `4`.


- channels (`Dictionary`): Dictionary of voxel data similar to the return value of
[ReadVoxelChannels()](Terrain.md). Keys
represent each channel ID with their respective value as an array of
3D data. The dictionary can support single or multiple channel inputs.

- `SolidMaterial` — The [Material](../enums/Material.md) material of the voxel. Note
  that [Water](../enums/Material.md) is not supported anymore; instead, a
  voxel that contains only water should be entered as
  `SolidMaterial = Enum.Material.Air, LiquidOccupancy = x`, where `x`
  is a number between `0` (exclusive) and `1` (inclusive).
- `SolidOccupancy` — The occupancy of the voxel's material as
  specified in the `SolidMaterial` channel. This should be a value
  between `0` (empty) and `1` (full).
- `LiquidOccupancy` — Specifies the occupancy of the
  [Water](../enums/Material.md) material in a voxel as a value between `0` (no
  water) and `1` (full of water). If the `SolidOccupancy` is 1 and the
  `SolidMaterial` is not [Air](../enums/Material.md), this will be `0`.


**Returns**

- result (`()`): 

**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

### Terrain:WriteVoxels

Sets a certain region of smooth terrain using table format.


Sets a region of smooth terrain from two 3D arrays: `materials` (an array
of [Material](../enums/Material.md) values) and `occupancy` (an array of numbers between
`0` and `1`). Both arrays must have dimensions that exactly match the
target region in voxels. The `region` must be aligned to the voxel grid,
`resolution` must be `4`, and the region cannot exceed 4,194,304 voxels.
For more granular channel control, see
[WriteVoxelChannels()](Terrain.md).


**Code Samples:** ["terrain-writevoxels-example"]

**Parameters**

- region (`Region3`): Target region to write to. Must be aligned to the voxel grid. Will
throw an error if region is too large.


- resolution (`float`): Voxel resolution. Must be `4`.


- materials (`Array`): 3D array of [Material](../enums/Material.md). Dimensions must exactly match the size of
the target region in voxels.


- occupancy (`Array`): 3D array of voxel occupancies (number between `0` and `1`). Dimensions
must exactly match the size of the target region in voxels.


**Returns**

- result (`()`): 

**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#terrain) — 33 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
