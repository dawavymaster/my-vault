---
title: FluidFidelity — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/FluidFidelity.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FluidFidelity.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FluidFidelity

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FluidFidelity.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines the geometric representation used to compute aerodynamic forces.


Determines the geometric representation used to compute aerodynamic forces and
torques for [MeshPart](../classes/MeshPart.md) and [PartOperation](../classes/PartOperation.md) instances.


## Items

### Automatic

Let the physics engine select the geometric representation for aerodynamic
force and torque calculations.


**Value:** 0

### UseCollisionGeometry

Use the current collision geometry specified by
[TriangleMeshPart.CollisionFidelity](../classes/TriangleMeshPart.md) for aerodynamic force and
torque calculations .


**Value:** 1

### UsePreciseGeometry

Force the engine to compute aerodynamic forces and torques using a more
precise geometry representation based on the original mesh. This option
may increase join and replication time if used on a large scale.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
