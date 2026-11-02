---
title: VectorForce — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/vector-force.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/vector-force.md
license: CC-BY-4.0 prose; MIT code samples
---

# VectorForce

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/vector-force.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mover constraints, including [VectorForce](../../reference/engine/classes/VectorForce.md), see [mover constraints](../mover-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



The [VectorForce](../../reference/engine/classes/VectorForce.md) constraint applies constant linear force on an assembly. The direction and strength of the force is determined by a [Vector3](../../reference/engine/datatypes/Vector3.md) and can be relative to an attachment on the part, another attachment, or the world coordinate system.

[Upstream media: Demo video of VectorForce constraint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/VectorForce-Demo.mp4)




Because the [VectorForce](../../reference/engine/classes/VectorForce.md) constraint applies **constant** force and acceleration, very high speeds may result if no other forces are involved. If you want to maintain a more steady velocity over time, use a [LinearVelocity](linear-velocity.md) constraint. Alternatively, if you only need **initial** velocity, set the [AssemblyLinearVelocity](../../reference/engine/classes/BasePart.md) property directly on the assembly.



## Force location

By default, force is applied to the assembly at the location of [Attachment0](../../reference/engine/classes/Constraint.md). Thus, if its center of mass is not aligned with the direction/point of force, torque will be applied as well. If desired, force can be focused at the center of mass by toggling on [ApplyAtCenterOfMass](../../reference/engine/classes/VectorForce.md).

<GridContainer numColumns="2">
  

    [Upstream media: Video showing ApplyAtCenterOfMass set to false](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/VectorForce-ApplyAtCenterOfMass-False.mp4)

    
ApplyAtCenterOfMass = **false**

  

  

    [Upstream media: Video showing ApplyAtCenterOfMass set to true](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/VectorForce-ApplyAtCenterOfMass-True.mp4)

    
ApplyAtCenterOfMass = **true**

  

</GridContainer>

## Relativity

By default, force is applied relative to [Attachment0](../../reference/engine/classes/Constraint.md). If the parent assembly rotates, the force will change direction to match the adjusted orientation of the attachment; visualize this behavior in how the thruster of a rocket pushes it forward, regardless of the rocket's rotation.

If [RelativeTo](../../reference/engine/classes/VectorForce.md) is set to **World**, force will be applied in world coordinates, independent of the parent or attachment orientations; visualize this behavior as a directional force like the wind blowing against an object.

If [RelativeTo](../../reference/engine/classes/VectorForce.md) is set to **Attachment1**, force will be applied relative to [Attachment1](../../reference/engine/classes/Constraint.md) and, if the attachment rotates, the force will change to match its orientation.

<GridContainer numColumns="2">
  

    [Upstream media: Video showing RelativeTo set to Attachment0](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/VectorForce-RelativeTo-Attachment0.mp4)

    
RelativeTo = **Attachment0**

  

  

    [Upstream media: Video showing RelativeTo set to World](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/VectorForce-RelativeTo-World.mp4)

    
RelativeTo = **World**

  

</GridContainer>

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
