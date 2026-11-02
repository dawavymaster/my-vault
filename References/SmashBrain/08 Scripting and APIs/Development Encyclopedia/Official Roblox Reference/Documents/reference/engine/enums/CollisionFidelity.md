---
title: CollisionFidelity — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CollisionFidelity.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CollisionFidelity.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CollisionFidelity

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CollisionFidelity.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines behavior of the collision hitbox for [MeshPart](../classes/MeshPart.md) and
[PartOperation](../classes/PartOperation.md) instances.


Determines behavior of the collision hitbox for [MeshPart](../classes/MeshPart.md) and
[PartOperation](../classes/PartOperation.md) instances. See
[here](../../../workspace/collisions.md#collision-fidelity) for a visual
representation of the various options.


## Items

### Default

Collision model uses a voxel-based convex-hull decomposition that is
relatively fast but may not be highly accurate, especially for holes,
doorways, and cavities in general.


**Value:** 0

### Hull

Collision model uses the convex hull of the visual mesh.


**Value:** 1

### Box

Collision model uses a bounding box that encompasses the visual mesh.


**Value:** 2

### PreciseConvexDecomposition

Collison model uses a convex-hull decomposition of the visual mesh which
is computed by a variation of an algorithm called HACD. This option is the
most accurate representation of collision geometry for complex objects
with built-in tolerances to reduce the total number of convex-hulls by
compromising on accuracy when justified.


**Value:** 3

### Tunable

Collision model that supports precision tuning of convex decomposition
fidelity.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
