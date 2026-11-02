---
title: OverlapParams — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/OverlapParams.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/OverlapParams.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# OverlapParams

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/OverlapParams.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Stores parameters used in boundary-querying functions.


The [OverlapParams](OverlapParams.md) data type stores parameters for use with
[WorldRoot](../classes/WorldRoot.md) boundary-querying functions, in particular
[WorldRoot:GetPartBoundsInBox()](../classes/WorldRoot.md),
[WorldRoot:GetPartBoundsInRadius()](../classes/WorldRoot.md) and
[WorldRoot:GetPartsInPart()](../classes/WorldRoot.md). The
[ExcludeInstances](OverlapParams.md) and
[IncludeInstances](OverlapParams.md) properties store a
set of objects and their descendants that will be excluded and included from
the query. The [OverlapParams.CollisionGroup](OverlapParams.md) property can specify a
collision group for the boundary query operation.

Unlike most data types in Luau, you can change all of the members of
[OverlapParams](OverlapParams.md) without creating a new object, allowing you to reuse
the same object repeatedly.


## Constructors

### OverlapParams.new

Returns a blank [OverlapParams](OverlapParams.md) object.


Returns a blank [OverlapParams](OverlapParams.md) object. Unlike other data type
constructors, this constructor does not have any parameters, so you should
set its properties appropriately.


## Properties

### OverlapParams.ExcludeInstances

An optional array of instances whose descendants will be excluded from the
query.


An optional array of instances whose descendants will be excluded from the
query. This property can be used simultaneously with
[IncludeInstances](OverlapParams.md) to allow for
mixed filtering, for example including a large folder but excluding
specific child instances. If an instance matches both an exclude and
include filter, exclusions take priority over inclusions.


**Type:** {Instance}?

### OverlapParams.IncludeInstances

An optional array of instances whose descendants will be included in the
query.


An optional array of instances whose descendants will be included in the
query. This property can be used simultaneously with
[ExcludeInstances](OverlapParams.md) to allow for
mixed filtering. If an instance matches both an exclude and include
filter, exclusions take priority over inclusions.

Setting `IncludeInstances` to `nil` versus an empty array (`{}`) has
opposite effects. `IncludeInstances = nil` is the most permissive filter
(includes everything), whereas `IncludeInstances = {}` is the most
restrictive filter (includes nothing).


**Type:** {Instance}?

### OverlapParams.MaxParts

The maximum amount of parts to be returned by the query.


The maximum amount of parts to be returned by the query. The default value
of zero (`0`) represents no limit.


**Type:** number

### OverlapParams.CollisionGroup

The collision group used for the operation.


Specifies a collision group for the operation. Parts in collision groups
that are set to **not** collide with this group are ignored. If this
property is omitted, the operation assumes the **Default** collision
group.


**Type:** string

### OverlapParams.Tolerance

Slightly increases the volume of the boundary-querying operation.


Slightly increases the volume of the boundary-querying operation, clamped
between `0` and `0.05` studs.


**Type:** number

### OverlapParams.RespectCanCollide

Determines whether the boundary-querying operation considers a part's
[BasePart.CanCollide](../classes/BasePart.md) property value over its
[BasePart.CanQuery](../classes/BasePart.md) value.


This property, if `true`, makes the boundary-querying operation use an
intersected part's [BasePart.CanCollide](../classes/BasePart.md) value in favor of its
[BasePart.CanQuery](../classes/BasePart.md) value when determining whether that part is
included in the array of spatial query results.


**Type:** bool

### OverlapParams.BruteForceAllSlow

When enabled, the query will ignore all part collision properties and
perform a brute-force check on every part.


When enabled, the query will ignore all part collision properties and
perform a brute-force check on every part. This will negatively impact
performance and should not be used in live experiences.


**Type:** bool

### OverlapParams.FilterDescendantsInstances

An array of objects whose descendants are used in filtering candidates.


An array of objects whose descendants are used in filtering candidates.
Note that this property has been superseded by
[ExcludeInstances](OverlapParams.md) and
[IncludeInstances](OverlapParams.md) which should be
used for new work.


**Type:** Array

### OverlapParams.FilterType

Determines whether the
[FilterDescendantsInstances](OverlapParams.md)
array is used as an exclude or include list.


Determines whether the
[FilterDescendantsInstances](OverlapParams.md)
array is used as an exclude or include list. Note that this property has
been superseded by
[ExcludeInstances](OverlapParams.md) and
[IncludeInstances](OverlapParams.md) which should be
used for new work.


**Type:** RaycastFilterType

## Methods

### OverlapParams:AddToFilter

Adds the instances provided to
[FilterDescendantsInstances](OverlapParams.md).


Adds the instances provided to
[FilterDescendantsInstances](OverlapParams.md).
Note that this property has been superseded by
[ExcludeInstances](OverlapParams.md) and
[IncludeInstances](OverlapParams.md) which should be
used for new work.


**Parameters**

- instances (`Instance | Array`): An instance or an array containing instances to add.


**Returns**

- result (`()`):

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#overlapparams) — 11 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
