---
title: Region3int16 — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Region3int16.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Region3int16.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Region3int16

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Region3int16.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a Region3 stored as two boundaries as opposed to position and size
components.


Not to be confused with [Region3](Region3.md), a separate class that fulfills a
different purpose.

The [Region3int16](Region3int16.md) data type represents a volume in 3D space similar
to an **axis-aligned rectangular prism**. It uses two [Vector3int16](Vector3int16.md)
to store the volume's bounds in the `Min` and `Max` properties. It is
constructed using `Region3int16.new(Min, Max)`, given the two
[Vector3int16](Vector3int16.md) bounds. This data type features no functions or
operations.

## Calculating Center and Size

This data type differs from [Region3](Region3.md) in that it stores its bounds
directly, rather than through a center and size combination. Nonetheless, it
is possible to calculate these dimensions using `Min` and `Max`:

```lua
local region = Region3int16.new(Vector3int16.new(0, 0, -3), Vector3int16.new(4, 4, 4))
local size = region.Max - region.Min
local center = (region.Max + region.Min) / 2
```

## Conversion to Region3

The following function can be used to convert a Region3int16 into a similar
[Region3](Region3.md). It does this by converting the `Min` and `Max` properties,
which are Vector3int16, into [Vector3](Vector3.md) used with
[Region3.new()](Region3.md).

```lua
local function Region3int16toRegion3(region16)
	return Region3.new(
		Vector3.new(region16.Min.X, region16.Min.Y, region16.Min.Z),
		Vector3.new(region16.Max.X, region16.Max.Y, region16.Max.Z)
	)
end
```

See also:

- [Region3](Region3.md), a similar data type


## Constructors

### Region3int16.new

Returns a new Region3int16 from the provided boundaries.


Returns a new Region3int16 from the provided boundaries.


**Parameters**

- min (`Vector3int16`): The lower bound of the region.


- max (`Vector3int16`): The upper bound of the region.


## Properties

### Region3int16.Min

The lower bound of the [Region3int16](Region3int16.md).


The lower bound of the [Region3int16](Region3int16.md), as passed to
[Region3int16.new()](Region3int16.md).


**Type:** Vector3int16

### Region3int16.Max

The upper bound of the [Region3int16](Region3int16.md).


The upper bound of the [Region3int16](Region3int16.md), as passed to
[Region3int16.new()](Region3int16.md).


**Type:** Vector3int16

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#region3int16) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
