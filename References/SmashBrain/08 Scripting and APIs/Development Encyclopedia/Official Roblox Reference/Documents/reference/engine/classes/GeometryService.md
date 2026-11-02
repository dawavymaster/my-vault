---
title: GeometryService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/GeometryService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GeometryService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GeometryService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GeometryService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Service containing geometric operations.


Service containing geometric operations not directly related to specific
objects.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Methods

### GeometryService:CalculateConstraintsToPreserve

Returns a table of [Constraints](Constraint.md) and
[Attachments](Attachment.md) which you may choose to preserve, along
with their respective parents.


Returns a table of [Constraints](Constraint.md) and
[Attachments](Attachment.md) which you may choose to preserve, along
with their respective parents. Iterating over this table lets you decide
whether to reparent recommended constraints and attachments to their
respective parents.

For more information and detailed examples, see
https://create.roblox.com/docs/parts/solid-modeling#in-experience-solid-modeling.


**Code Samples:** ["GeometryService-CalculateConstraintsToPreserve"]

**Parameters**

- source (`Instance`): An original object that the solid modeling operation was performed on,
for example `part` in
[UnionAsync()](GeometryService.md).


- destination (`Array`): Array of resulting [BaseParts](BasePart.md) from the solid modeling
operation, for example the results of
[UnionAsync()](GeometryService.md).


- options (`Dictionary`): Options dictionary for the method:

- `tolerance` — The distance tolerance, in regards to
  [Attachment](Attachment.md) preservation, between the attachment and the
  closest point on the original part's surface versus the closest
  point on the resulting part's surface. If the resulting distance
  following the solid modeling operation is greater than this value,
  the [Parent](Instance.md) of attachments and their
  associated constraints will be `nil` in the returned recommendation
  table.
- `weldConstraintPreserve` — A [WeldConstraintPreserve](../enums/WeldConstraintPreserve.md) enum
  value describing how [WeldConstraints](WeldConstraint.md) are
  preserved in the resulting recommendation table.
- `dropAttachmentsWithoutConstraints` — Boolean with default of
  `true`. If set to `false`, [Attachments](Attachment.md) that have
  no [Constraints](Constraint.md) will be preserved.


**Returns**

- result (`Array`): Table containing information for general case
[Constraints](Constraint.md),
[NoCollisionConstraints](NoCollisionConstraint.md), and
[WeldConstraints](WeldConstraint.md). In cases where an
[Attachment](Attachment.md) or [Constraint](Constraint.md) should be dropped, its
respective parent will be `nil`.

For general case [Constraints](Constraint.md) such as
[HingeConstraint](HingeConstraint.md):

<table size="small">
<thead>
  <tr>
    <th>Key</th>
    <th>Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><code>Attachment</code></td>
    <td><code>Class.Attachment</code></td>
  </tr>
  <tr>
    <td><code>Constraint</code></td>
    <td><code>Class.Constraint</code> or <code>nil</code></td>
  </tr>
  <tr>
    <td><code>AttachmentParent</code></td>
    <td><code>Class.BasePart</code> or <code>nil</code></td>
  </tr>
  <tr>
    <td><code>ConstraintParent</code></td>
    <td><code>Class.BasePart</code> or <code>nil</code></td>
  </tr>
</tbody>
</table>

For [WeldConstraints](WeldConstraint.md):

<table size="small">
<thead>
  <tr>
    <th>Key</th>
    <th>Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><code>WeldConstraint</code></td>
    <td><code>Class.WeldConstraint</code></td>
  </tr>
  <tr>
    <td><code>WeldConstraintParent</code></td>
    <td><code>Class.BasePart</code> or <code>nil</code></td>
  </tr>
  <tr>
    <td><code>WeldConstraintPart0</code></td>
    <td><code>Class.BasePart</code></td>
  </tr>
  <tr>
    <td><code>WeldConstraintPart1</code></td>
    <td><code>Class.BasePart</code></td>
  </tr>
</tbody>
</table>

For [NoCollisionConstraints](NoCollisionConstraint.md):

<table size="small">
<thead>
  <tr>
    <th>Key</th>
    <th>Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><code>NoCollisionConstraint</code></td>
    <td><code>Class.NoCollisionConstraint</code></td>
  </tr>
  <tr>
    <td><code>NoCollisionConstraintParent</code></td>
    <td><code>Class.BasePart</code> or <code>nil</code></td>
  </tr>
  <tr>
    <td><code>NoCollisionConstraintPart0</code></td>
    <td><code>Class.BasePart</code></td>
  </tr>
  <tr>
    <td><code>NoCollisionConstraintPart1</code></td>
    <td><code>Class.BasePart</code></td>
  </tr>
</tbody>
</table>


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["CSG"]

### GeometryService:FragmentAsync

Breaks a [BasePart](BasePart.md) into multiple [MeshPart](MeshPart.md) instances,
according to the pattern of points passed in, by using voronoi
decomposition.


Breaks a [BasePart](BasePart.md) into multiple [MeshPart](MeshPart.md) instances,
according to the pattern of points passed in, by using voronoi
decomposition. [Terrain](Terrain.md) is not supported. Similar to
[Clone()](Instance.md), the returned parts have no set
[Parent](Instance.md).

For more information and detailed examples, see
https://create.roblox.com/docs/parts/solid-modeling#in-experience-solid-modeling.


**Code Samples:** ["GeometryService-FragmentAsync"]

**Parameters**

- part (`BasePart`): A [Part](Part.md), [PartOperation](PartOperation.md), or [MeshPart](MeshPart.md) to operate
on.


- sites (`Array`): Array of `Vector3` defining the site positions. Each site will become
a separate part. You can also provide a jagged 2D array of `Vector3`
by including inner arrays of `Vector3` as elements of the outer array.
Each inner array will have all of its voronoi cells merged into a
single part. [GeometryService:GenerateFragmentSites](GeometryService.md) can be used
to easily create this input.


- options (`Dictionary`): Options table containing all the controls for the method:

- `CollisionFidelity` — The value of
  [CollisionFidelity](TriangleMeshPart.md) in the
  resulting parts, with one caveat: If a 2D array of sites is
  provided, this collision fidelity will only be applied to parts
  which came from more than one site. The others will be given `Hull`
  precision.
- `RenderFidelity` — The value of
  [RenderFidelity](MeshPart.md) in the resulting
  parts.
- `FluidFidelity` — The value of
  [FluidFidelity](TriangleMeshPart.md) in the
  resulting parts.
- `SplitApart` — Boolean controlling whether a part should be split
  into multiple parts if it contains multiple connected components.
  Default is `true` (split).


**Returns**

- result (`Array`): Array of [MeshPart](MeshPart.md) along with mapping info. Each array element
is a Dictionary with two elements:
`{ “Instance”: instance, “Index”: index }`. `Index` is the index in
the outer array of sites; in other words, it tells you which group of
sites this instance came from. Note that it is possible for multiple
instances to have the same index, if SplitApart is `true`.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["CSG"]

### GeometryService:GenerateFragmentSites

Provides an array of positions which can easily be passed into
`FragmentAsync` to perform simple types of destruction.


Provides an array of positions which can easily be passed into
[FragmentAsync()](GeometryService.md) to perform common
types of destruction: Fragmenting an entire [BasePart](BasePart.md) into pieces,
or a localized area of a [BasePart](BasePart.md) into pieces.

The positions outputted are partially random, so the output should not be
relied on to look exactly the same as the first time it is run with the
same parameters.

For more information and detailed examples, see
https://create.roblox.com/docs/parts/solid-modeling#in-experience-solid-modeling.
Luau code to mimic this API has also been provided on that page, which can
be freely modified if a slightly different effect is desired.


**Code Samples:** ["GeometryService-GenerateFragmentSites"]

**Parameters**

- part (`BasePart`): The [Part](Part.md), [PartOperation](PartOperation.md), or [MeshPart](MeshPart.md) which you
are planning to pass into
[FragmentAsync()](GeometryService.md). This is
necessary to make the fragment site generation and the subsequent
[FragmentAsync()](GeometryService.md) call
efficient.


- options (`Dictionary`): Options table containing all the controls for the method:

- `SiteSpacing` — The approximate distance between sites, which
  directly corresponds to the diameter of the resulting fragments. If
  not specified, a reasonable value will be chosen.
- `Origin` — If provided, this will be the center of the area to be
  fragmented. If not provided, the entire object will be fragmented.
- `Radius` — If provided, this will be the center of the area to be
  fragmented. Either `Origin` and `Radius` should both be provided, or
  neither.


**Returns**

- result (`Array`): An array of `Vector3` which is typically passed into
[FragmentAsync()](GeometryService.md). The output
depends on the options provided. If `Origin` and `Radius` are
provided, then the output array will contain several `Vector3`
elements which will all be located within the radius, but the first
element of the array will be an inner array containing many `Vector3`
sites which are outside the radius. If `Origin` and `Radius` are not
provided, the output will simply be an array of `Vector3` positions
within the extents of the input `part`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["CSG"]

### GeometryService:IntersectAsync

Creates one or more [PartOperations](PartOperation.md) or
[MeshParts](MeshPart.md) from the intersecting geometry of multiple
parts.


Creates one or more [PartOperations](PartOperation.md) or
[MeshParts](MeshPart.md) from the intersecting geometry of multiple
parts. Primitive [Parts](Part.md), [PartOperations](PartOperation.md),
and [MeshParts](MeshPart.md) are supported as inputs, but not
[Terrain](Terrain.md).

Similarly to [Clone()](Instance.md), the returned parts have no
set [Parent](Instance.md). In most cases, you should parent the
results to the same place as the main part, then
[Destroy()](Instance.md) the original parts.

This function replaces [BasePart:IntersectAsync()](BasePart.md). Go to that page
for a description of the differences.

For more information and detailed examples, see
https://create.roblox.com/docs/parts/solid-modeling#in-experience-solid-modeling.


**Code Samples:** ["GeometryService-IntersectAsync"]

**Parameters**

- part (`Instance`): Main [Part](Part.md), [PartOperation](PartOperation.md), or [MeshPart](MeshPart.md) to
operate on.


- parts (`Array`): Array of other parts to intersect with the main part.


- options (`Dictionary`): Options table containing all the controls for the method:

- `CollisionFidelity` — The value of
  [CollisionFidelity](TriangleMeshPart.md) in the
  resulting parts.
- `RenderFidelity` — The value of
  [RenderFidelity](PartOperation.md) or
  [RenderFidelity](MeshPart.md) in the resulting
  parts.
- `FluidFidelity` — The value of
  [FluidFidelity](TriangleMeshPart.md) in the
  resulting parts.
- `SplitApart` — Boolean controlling whether the objects should all be
  kept together or properly split apart. Default is `true` (split).


**Returns**

- result (`Array`): One or more [PartOperations](PartOperation.md) or
[MeshParts](MeshPart.md). If the input contained any
[MeshParts](MeshPart.md), then the results will always be
[MeshParts](MeshPart.md).


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["CSG"]

### GeometryService:SubtractAsync

Creates one or more [PartOperations](PartOperation.md) or
[MeshParts](MeshPart.md) from one part minus the space occupied by other
parts.


Creates one or more [PartOperations](PartOperation.md) or
[MeshParts](MeshPart.md) consisting of the space occupied by one part
minus the space occupied by the other parts. Primitive [Parts](Part.md),
[PartOperations](PartOperation.md), and [MeshParts](MeshPart.md) are
supported as inputs, but not [Terrain](Terrain.md).

Similarly to [Clone()](Instance.md), the returned parts have no
set [Parent](Instance.md). In most cases, you should parent the
results to the same place as the main part, then
[Destroy()](Instance.md) the original parts.

This function replaces [BasePart:SubtractAsync()](BasePart.md). Go to that page
for a description of the differences.

For more information and detailed examples, see
https://create.roblox.com/docs/parts/solid-modeling#in-experience-solid-modeling.


**Code Samples:** ["GeometryService-SubtractAsync"]

**Parameters**

- part (`Instance`): Main [Part](Part.md), [PartOperation](PartOperation.md), or [MeshPart](MeshPart.md) to
operate on.


- parts (`Array`): Array of parts to subtract from the main part.


- options (`Dictionary`): Options table containing all the controls for the method:

- `CollisionFidelity` — The value of
  [CollisionFidelity](TriangleMeshPart.md) in the
  resulting parts.
- `RenderFidelity` — The value of
  [RenderFidelity](PartOperation.md) or
  [RenderFidelity](MeshPart.md) in the resulting
  parts.
- `FluidFidelity` — The value of
  [FluidFidelity](TriangleMeshPart.md) in the
  resulting parts.
- `SplitApart` — Boolean controlling whether the objects should all be
  kept together or properly split apart. Default is `true` (split).


**Returns**

- result (`Array`): One or more [PartOperations](PartOperation.md) or
[MeshParts](MeshPart.md). If the input contained any
[MeshParts](MeshPart.md), then the results will always be
[MeshParts](MeshPart.md).


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["CSG"]

### GeometryService:SweepPartAsync

Creates a [MeshPart](MeshPart.md) which has the shape of the input part
stretched/dragged through the given set of `CFrame` positions.


Creates a [MeshPart](MeshPart.md) which has the shape of the input part
stretched/dragged through the given set of `CFrame` positions. The exact
shape of the result is defined as the union of the convex hulls of each
adjacent pair of `CFrames`.

If a single `CFrame` is provided, the result will be a convex hull of the
input part.

For more information and detailed examples, see
https://create.roblox.com/docs/parts/solid-modeling#in-experience-solid-modeling.


**Code Samples:** ["GeometryService-SweepPartAsync"]

**Parameters**

- part (`BasePart`): A [Part](Part.md), [PartOperation](PartOperation.md), or [MeshPart](MeshPart.md) to operate
on.


- cframes (`Array`): Array of coordinate frames to sweep parts through.


- options (`Dictionary`): Options table containing all the controls for the method:

- `CollisionFidelity` — The value of
  [CollisionFidelity](TriangleMeshPart.md) in the
  resulting parts.
- `RenderFidelity` — The value of
  [RenderFidelity](MeshPart.md) in the resulting
  parts.
- `FluidFidelity` — The value of
  [FluidFidelity](TriangleMeshPart.md) in the
  resulting parts.


**Returns**

- result (`MeshPart`): A new [MeshPart](MeshPart.md) with the swept geometry.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["CSG"]

### GeometryService:UnionAsync

Creates one or more [PartOperations](PartOperation.md) or
[MeshParts](MeshPart.md) from one part plus the space occupied by other
parts.


Creates one or more [PartOperations](PartOperation.md) or
[MeshParts](MeshPart.md) consisting of the space occupied by one part
plus the space occupied by the other parts. Primitive [Parts](Part.md),
[PartOperations](PartOperation.md), and [MeshParts](MeshPart.md) are
supported as inputs, but not [Terrain](Terrain.md).

Similarly to [Clone()](Instance.md), the returned parts have no
set [Parent](Instance.md). In most cases, you should parent the
results to the same place as the main part, then
[Destroy()](Instance.md) the original parts.

This function replaces [BasePart:UnionAsync()](BasePart.md). Go to that page for
a description of the differences.

For more information and detailed examples, see
https://create.roblox.com/docs/parts/solid-modeling#in-experience-solid-modeling.


**Code Samples:** ["GeometryService-UnionAsync"]

**Parameters**

- part (`Instance`): Main [Part](Part.md), [PartOperation](PartOperation.md), or [MeshPart](MeshPart.md) to
operate on.


- parts (`Array`): Array of parts to union with the main part.


- options (`Dictionary`): Options table containing all the controls for the method:

- `CollisionFidelity` — The value of
  [CollisionFidelity](TriangleMeshPart.md) in the
  resulting parts.
- `RenderFidelity` — The value of
  [RenderFidelity](PartOperation.md) or
  [RenderFidelity](MeshPart.md) in the resulting
  parts.
- `FluidFidelity` — The value of
  [FluidFidelity](TriangleMeshPart.md) in the
  resulting parts.
- `SplitApart` — Boolean controlling whether the objects should all be
  kept together or properly split apart. Default is `true` (split).


**Returns**

- result (`Array`): One or more [PartOperations](PartOperation.md) or
[MeshParts](MeshPart.md). If the input contained any
[MeshParts](MeshPart.md), then the results will always be
[MeshParts](MeshPart.md).


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["CSG"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#geometryservice) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
