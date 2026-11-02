---
title: PrimitiveType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PrimitiveType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PrimitiveType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PrimitiveType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PrimitiveType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies the base primitive shape of a [BasePart](../classes/BasePart.md) node within a CSG
operation graph.


Identifies the base primitive shape of a [BasePart](../classes/BasePart.md) node within a CSG
(Constructive Solid Geometry) operation graph (`OperationGraph`). Used when
performing union, negate, and intersect operations to determine how each input
part's geometry is represented during the operation.


## Items

### Null

Sentinel value indicating no valid primitive shape; used for uninitialized
or invalid nodes in a CSG operation graph.


**Value:** 0

### Ball

A spherical primitive shape, corresponding to the ball/sphere geometry of
a [Part](../classes/Part.md).


**Value:** 1

### Cylinder

A cylindrical primitive shape, corresponding to the cylinder geometry of a
[Part](../classes/Part.md).


**Value:** 2

### Block

A box primitive shape, corresponding to the standard rectangular block
geometry of a [Part](../classes/Part.md); the default primitive type for new Part nodes
in a CSG operation graph.


**Value:** 3

### Wedge

A wedge primitive shape, corresponding to the geometry of a
[WedgePart](../classes/WedgePart.md).


**Value:** 4

### CornerWedge

A corner wedge primitive shape, corresponding to the geometry of a
[CornerWedgePart](../classes/CornerWedgePart.md).


**Value:** 5

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
