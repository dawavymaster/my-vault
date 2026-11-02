---
title: Ray — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Ray.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Ray.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Ray

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Ray.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a line with a starting point that casts infinitely in a specific
direction.


The [Ray](Ray.md) data type represents a half-line, finite in one direction
but infinite in the other. It can be defined by a 3D point, where the line
originates from, and a direction vector, which is the direction it goes in.


## Constructors

### Ray.new

Returns a [Ray](Ray.md) with the given `Origin` and `Direction`.


Returns a new [Ray](Ray.md) with given `Origin` and `Direction`.


**Parameters**

- Origin (`Vector3`): The starting point of the ray in 3D space.


- Direction (`Vector3`): The direction vector of the ray. Does not need to be a unit vector.


## Properties

### Ray.Unit

The [Ray](Ray.md) with a normalized direction (the direction has a
magnitude of `1`).


The [Ray](Ray.md) with a normalized direction (the direction has a
magnitude of `1`).


**Type:** Ray

### Ray.Origin

The position of the origin.


The position of the origin.


**Type:** Vector3

### Ray.Direction

The direction vector of the [Ray](Ray.md).


The direction vector of the [Ray](Ray.md).


**Type:** Vector3

## Methods

### Ray:ClosestPoint

Returns a [Vector3](Vector3.md) projected onto the ray so that it is within
the [Ray](Ray.md) line of sight.


Returns a [Vector3](Vector3.md) projected onto the ray so that it is within
the [Ray](Ray.md) line of sight.

**Note:** the [Ray](Ray.md) **must** be a unit ray for this method to
behave as expected!


**Parameters**

- point (`Vector3`): The point in 3D space to project onto the ray.


**Returns**

- result (`Vector3`): The point on the ray closest to the given point, or the ray origin if
the projection falls behind it.


### Ray:Distance

Returns the distance between the given point and the closest point on the
[Ray](Ray.md).


Returns the distance between the given point and the point on the ray
nearest to the given point ([Ray.ClosestPoint(point)](https://create.roblox.com/docs/reference/engine/datatypes/Ray.md%29).


**Parameters**

- point (`Vector3`): The point in 3D space to measure distance from.


**Returns**

- result (`number`): The shortest distance between the given point and the closest point on
the ray.

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#ray) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
