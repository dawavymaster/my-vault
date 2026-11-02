---
title: Region3 — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Region3.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Region3.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Region3

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Region3.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes a rectangular volume in 3D space.


The [Region3](Region3.md) data type describes a volume in 3D space similar to an
**axis-aligned rectangular prism**. It is commonly used with [Terrain](../classes/Terrain.md)
functions and functions that detect parts within a volume, such as
[WorldRoot:FindPartsInRegion3()](../classes/WorldRoot.md).

The prism's center is accessible using the [Region3.CFrame](Region3.md) property
and the prism's size is accessible through the [Region3.Size](Region3.md)
property. Note that the components of this property may be **negative**.

The [Region3:ExpandToGrid()](Region3.md) method returns a new [Region3](Region3.md)
whose bounds comply with a provided resolution value. The resulting volume may
be equal to or greater than the original volume, but never smaller.

See also:

- [Region3int16](Region3int16.md)


## Constructors

### Region3.new

Returns a new [Region3](Region3.md) using the provided vectors as boundaries.


Returns a new [Region3](Region3.md) given the [Vector3](Vector3.md) bounds of
the rectangular prism volume.

Note that the order of the provided bounds matters: by switching them, the
polarity of the size components will switch. It is possible to create a
[Region3](Region3.md) with a **negative volume**.


**Parameters**

- min (`Vector3`): The lower corner of the rectangular volume.


- max (`Vector3`): The upper corner of the rectangular volume.


## Properties

### Region3.CFrame

The center location and rotation of the [Region3](Region3.md).


The [CFrame](CFrame.md) representing the center position and orientation of
the [Region3](Region3.md). The position component is the midpoint of the
`min` and `max` vectors passed to [Region3.new()](Region3.md), computed as
`(min + max) / 2`. Because a [Region3](Region3.md) is always axis-aligned,
the rotation component of the returned [CFrame](CFrame.md) is always the
identity (no rotation). This property is read-only.


**Type:** CFrame

### Region3.Size

The 3D size of the [Region3](Region3.md).


The size of the [Region3](Region3.md) as a [Vector3](Vector3.md), equal to
`max - min` from the constructor arguments. Individual components may be
**negative** if the corresponding component of `min` is greater than `max`
in the call to [Region3.new()](Region3.md). This property is read-only.


**Type:** Vector3

## Methods

### Region3:ExpandToGrid

Expands the [Region3](Region3.md) to fit a grid based on the provided
resolution.


Expands the [Region3](Region3.md) based on the provided resolution and
returns the expanded [Region3](Region3.md) aligned to the [Terrain](../classes/Terrain.md)
voxel grid.


**Parameters**

- resolution (`number`): The grid resolution to align the region bounds to, in studs. Must be a
positive number.


**Returns**

- result (`Region3`): A new Region3 whose minimum bounds are floored and maximum bounds are
ceiled to the nearest multiple of `resolution`.

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#region3) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
