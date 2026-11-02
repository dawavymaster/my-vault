---
title: TriangleMeshPart — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TriangleMeshPart.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TriangleMeshPart.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TriangleMeshPart

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TriangleMeshPart.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Abstract intermediate class that manages physical geometry properties for
PartOperations and MeshParts.


TriangleMeshPart is an abstract intermediate class from which [MeshPart](MeshPart.md)
and [PartOperation](PartOperation.md) inherit. It was created to consolidate the
management of physical geometry properties between the two sub-classes. It
implements the read-only
[CollisionFidelity](TriangleMeshPart.md) and
[CollisionPrecision](TriangleMeshPart.md).


**Inherits:** [BasePart](BasePart.md)

**Descendants:** [MeshPart](MeshPart.md), [PartOperation](PartOperation.md)

**Tags:** ["NotCreatable", "NotBrowsable"]

**Memory Category:** Instances

## Properties

### TriangleMeshPart.CollisionFidelity

Determines the level of detail the part's physics will adhere to its mesh.


This property determines how the collision model of the
[TriangleMeshPart](TriangleMeshPart.md) relates to the actual geometry of the mesh. This
property cannot be read or manipulated by scripts during runtime.

See [here](../../../workspace/collisions.md#collision-fidelity) for a
visual representation of the various options.


**Type:** CollisionFidelity

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Collision

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

### TriangleMeshPart.CollisionPrecision

Quantifies how precise or performant a [CollisionFidelity.Tunable](../enums/CollisionFidelity.md)
collision geometry is, from `0` to `1`.


This property describes the precision-to-performance tradeoff of the
part's collision geometry when [TriangleMeshPart.CollisionFidelity](TriangleMeshPart.md)
is set to [CollisionFidelity.Tunable](../enums/CollisionFidelity.md). A value of `0` favors maximum
performance with the simplest collision mesh, while a value of `1` favors
maximum precision with a collision mesh that closely matches the visual
mesh.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Collision

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

### TriangleMeshPart.FluidFidelity

Determines the geometric representation used to compute aerodynamic forces
and torques.


Controls which geometric representation the physics engine uses when it
computes aerodynamic (fluid) forces and torques for the part. It defaults
to [FluidFidelity.Automatic](../enums/FluidFidelity.md), in which the engine selects a
representation on your behalf.

- [FluidFidelity.Automatic](../enums/FluidFidelity.md) — the engine chooses the representation;
  it currently evaluates fluid forces against the part's collision
  geometry.
- [FluidFidelity.UseCollisionGeometry](../enums/FluidFidelity.md) — fluid forces are evaluated
  against the part's collision geometry, matching the shape used for
  collision detection.
- [FluidFidelity.UsePreciseGeometry](../enums/FluidFidelity.md) — fluid forces are evaluated
  against the part's precise mesh geometry, producing more accurate forces
  at a higher computational cost.

Because this property has plugin-level write security, it is configured in
Studio rather than assigned by runtime scripts.

This setting only affects a part while fluid forces are active for the
place, which is governed by [Workspace.FluidForces](Workspace.md) (an
[FluidForces](../enums/FluidForces.md) value that defaults to `Default`; setting it to
`Experimental` enables the aerodynamic force model). When fluid forces are
not applied to the part, the chosen fidelity has no effect.


**Type:** FluidFidelity

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

### TriangleMeshPart.MeshSize

The original size of the part's source mesh geometry, before any scaling
applied through [BasePart.Size](BasePart.md).


This read-only property reports the size of the part's mesh geometry when
it was loaded, as width, height, and depth in studs. It is not affected by
resizing the part through [BasePart.Size](BasePart.md), so dividing
[BasePart.Size](BasePart.md) by `MeshSize` gives the scale factor currently
applied to the mesh's visual and physical geometry.


**Type:** Vector3

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#trianglemeshpart) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
