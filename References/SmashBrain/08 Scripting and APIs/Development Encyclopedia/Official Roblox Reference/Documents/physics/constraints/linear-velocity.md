---
title: LinearVelocity — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/linear-velocity.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/linear-velocity.md
license: CC-BY-4.0 prose; MIT code samples
---

# LinearVelocity

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/linear-velocity.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mover constraints, including [LinearVelocity](../../reference/engine/classes/LinearVelocity.md), see [mover constraints](../mover-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



A [LinearVelocity](../../reference/engine/classes/LinearVelocity.md) constraint applies force on an assembly to maintain a constant velocity. It can be set to apply force along a [Vector3](../../reference/engine/datatypes/Vector3.md), line, or 2D&nbsp;plane.

[Upstream media: Demo video of LinearVelocity constraint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/LinearVelocity-Demo.mp4)




The [LinearVelocity](../../reference/engine/classes/LinearVelocity.md) constraint applies a force that attempts to maintain a **constant** linear velocity. If you want to control the amount of force applied, use a [VectorForce](vector-force.md) constraint. Alternatively, if you only need **initial** linear velocity, set the [AssemblyLinearVelocity](../../reference/engine/classes/BasePart.md) property directly on the assembly.



## Relativity

Application of velocity can be controlled through the constraint's [RelativeTo](../../reference/engine/classes/LinearVelocity.md) property. If set to [World](../../reference/engine/enums/ActuatorRelativeTo.md), force will be applied in world coordinates, independent of the parent or attachment orientations. If set to [Attachment0](../../reference/engine/enums/ActuatorRelativeTo.md) or [Attachment1](../../reference/engine/enums/ActuatorRelativeTo.md), force will be applied relative to [Attachment0](../../reference/engine/classes/Constraint.md) or [Attachment1](../../reference/engine/classes/Constraint.md) respectively.

<GridContainer numColumns="2">
  

    [Upstream media: Video showing relative behavior set to world space](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/LinearVelocity-RelativeTo-World.mp4)

    
RelativeTo = **World**

  

  

    [Upstream media: Video showing relative behavior set to Attachment0](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/LinearVelocity-RelativeTo-Attachment0.mp4)

    
RelativeTo = **Attachment0**

  

</GridContainer>

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
