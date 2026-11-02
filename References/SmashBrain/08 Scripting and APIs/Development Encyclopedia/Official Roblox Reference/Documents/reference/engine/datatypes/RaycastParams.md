---
title: RaycastParams — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/RaycastParams.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RaycastParams.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RaycastParams

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RaycastParams.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container for parameters used in raycasting operations.


The [RaycastParams](RaycastParams.md) data type stores parameters for
[WorldRoot:Raycast()](../classes/WorldRoot.md) operations. The
[ExcludeInstances](RaycastParams.md) and
[IncludeInstances](RaycastParams.md) properties store a
set of objects and their descendants that will be excluded and included from
the query. The [RaycastParams.IgnoreWater](RaycastParams.md) property can be used to
ignore [Terrain](../classes/Terrain.md) water, and the [RaycastParams.CollisionGroup](RaycastParams.md)
property can specify a collision group for the raycasting operation.

This object is different from the similarly named [RaycastResult](RaycastResult.md)
which provides the results of a raycast.

Unlike most data types in Luau, you can change all of the members of
[RaycastParams](RaycastParams.md) without creating a new object, allowing you to reuse
the same object repeatedly.


## Constructors

### RaycastParams.new

Returns a blank [RaycastParams](RaycastParams.md).


Returns a blank [RaycastParams](RaycastParams.md) object. Unlike other data type
constructors, this constructor does not have any parameters, so you should
set its properties appropriately.


## Properties

### RaycastParams.ExcludeInstances

An optional array of instances whose descendants will be excluded from the
query.


An optional array of instances whose descendants will be excluded from the
query. This property can be used simultaneously with
[IncludeInstances](RaycastParams.md) to allow for
mixed filtering, for example including a large folder but excluding
specific child instances. If an instance matches both an exclude and
include filter, exclusions take priority over inclusions.


**Type:** {Instance}?

### RaycastParams.IncludeInstances

An optional array of instances whose descendants will be included in the
query.


An optional array of instances whose descendants will be included in the
query. This property can be used simultaneously with
[ExcludeInstances](RaycastParams.md) to allow for
mixed filtering. If an instance matches both an exclude and include
filter, exclusions take priority over inclusions.

Setting `IncludeInstances` to `nil` versus an empty array (`{}`) has
opposite effects. `IncludeInstances = nil` is the most permissive filter
(includes everything), whereas `IncludeInstances = {}` is the most
restrictive filter (includes nothing).


**Type:** {Instance}?

### RaycastParams.IgnoreWater

Determines whether the water material is considered when raycasting
against [Terrain](../classes/Terrain.md).


Determines whether the water material is considered when raycasting
against [Terrain](../classes/Terrain.md).


**Type:** bool

### RaycastParams.CollisionGroup

The collision group used for the operation.


Specifies a collision group for the raycasting operation. Parts in
collision groups that are set to **not** collide with this group are
ignored. If this property is omitted, the raycast assumes the **Default**
collision group.


**Type:** string

### RaycastParams.RespectCanCollide

Determines whether the raycast operation considers a part's
[CanCollide](../classes/BasePart.md) property value over its
[CanQuery](../classes/BasePart.md) value.


This property, if `true`, makes the raycast operation use an intersected
part's [CanCollide](../classes/BasePart.md) value in favor of its
[CanQuery](../classes/BasePart.md) value when determining whether that
part is included in the [RaycastResult](RaycastResult.md).


**Type:** bool

### RaycastParams.BruteForceAllSlow

When enabled, the query will ignore all part collision properties and
perform a brute-force check on every part.


When enabled, the query will ignore all part collision properties and
perform a brute-force check on every part. This will negatively impact
performance and should not be used in live experiences.


**Type:** bool

### RaycastParams.Margin

Expands the cast shape uniformly in every direction.


Expands the cast shape uniformly in every direction. Must be finite and
greater than or equal to `0`. Defaults to `0`.

`Margin` applies to [WorldRoot:Shapecast()](../classes/WorldRoot.md),
[WorldRoot:Blockcast()](../classes/WorldRoot.md), [WorldRoot:Spherecast()](../classes/WorldRoot.md) and
[WorldRoot:Raycast()](../classes/WorldRoot.md). The expanded shape is what the maximum-size
limit is checked against, so a large `Margin` can make an otherwise valid
cast throw.

Setting a non-zero `Margin` on a [WorldRoot:Raycast()](../classes/WorldRoot.md) makes the
operation behave as a sphere cast of that radius.


**Type:** number

### RaycastParams.SizeGradient

Scales the cast shape over the length of the cast, tapering the swept
volume.


Scales the cast shape over the length of the cast. Must be finite and
greater than or equal to `-1`. Defaults to `0`, which casts the shape at a
constant size.

The shape starts at its original size and is scaled by `1 + SizeGradient`
by the end of the cast, interpolating in between. A `SizeGradient` of
`0.5` finishes the cast 50% larger, `-0.5` finishes it at half size, and
`-1` shrinks it away entirely.

`SizeGradient` scales the shape's own size, not
[Margin](RaycastParams.md), so a cast with both keeps its
margin at a constant width along the way. [WorldRoot:Spherecast()](../classes/WorldRoot.md)
is the exception: radius and margin are one and the same for a sphere, so
both scale together.


**Type:** number

### RaycastParams.FilterDescendantsInstances

An array of objects whose descendants are used to filter raycasting
candidates.


An array of objects whose descendants are used to filter raycasting
candidates. Note that this property has been superseded by
[ExcludeInstances](RaycastParams.md) and
[IncludeInstances](RaycastParams.md) which should be
used for new work.


**Type:** Array

### RaycastParams.FilterType

Determines whether the
[FilterDescendantsInstances](RaycastParams.md)
array is used as an exclude or include list.


Determines whether the
[FilterDescendantsInstances](RaycastParams.md)
array is used as an exclude or include list. Note that this property has
been superseded by
[ExcludeInstances](RaycastParams.md) and
[IncludeInstances](RaycastParams.md) which should be
used for new work.


**Type:** RaycastFilterType

## Methods

### RaycastParams:AddToFilter

Adds the instances provided to
[FilterDescendantsInstances](RaycastParams.md).


Adds the instances provided to
[FilterDescendantsInstances](RaycastParams.md).
Note that this property has been superseded by
[ExcludeInstances](RaycastParams.md) and
[IncludeInstances](RaycastParams.md) which should be
used for new work.


**Parameters**

- instances (`Instance | Array`): An instance or an array containing instances to add.


**Returns**

- result (`()`):

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#raycastparams) — 11 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
