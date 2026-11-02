---
title: Plane — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/plane.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/plane.md
license: CC-BY-4.0 prose; MIT code samples
---

# Plane

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/plane.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mechanical constraints, including [PlaneConstraint](../../reference/engine/classes/PlaneConstraint.md), see [Mechanical constraints](../mechanical-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



A [PlaneConstraint](../../reference/engine/classes/PlaneConstraint.md) moves its [Attachment0](../../reference/engine/classes/Constraint.md) and [Attachment1](../../reference/engine/classes/Constraint.md) into a position/orientation along a plane whose normal vector is the primary axis of [Attachment0](../../reference/engine/classes/Constraint.md). Both parent assemblies remain free to translate and rotate unless otherwise constrained.

[Upstream media: Demo video of PlaneConstraint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Plane-Demo.mp4)


Compare the following examples for how the orientation of [Attachment0](../../reference/engine/classes/Constraint.md) defines the plane, while the orientation of [Attachment1](../../reference/engine/classes/Constraint.md) has no bearing.



  

### Orientation = (0, 0, 90)


    [Upstream media: Attachment0 oriented to (0, 0, 90)](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Plane-Attachment0-1.jpg)
  

  

### Orientation = (-45, 0, 90)


    [Upstream media: Attachment0 oriented to (-45, 0, 90)](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Plane-Attachment0-2.jpg)

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
