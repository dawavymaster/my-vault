---
title: Torque — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/torque.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/torque.md
license: CC-BY-4.0 prose; MIT code samples
---

# Torque

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/torque.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mover constraints, including [Torque](../../reference/engine/classes/Torque.md), see [mover constraints](../mover-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



A [Torque](../../reference/engine/classes/Torque.md) constraint applies constant torque on an assembly from its center of mass.

[Upstream media: Demo video of Torque constraint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Torque-Demo.mp4)




Because the [Torque](../../reference/engine/classes/Torque.md) constraint applies **constant** torque and angular acceleration, very high speeds may result if no other forces are involved. If you want to maintain a more steady velocity over time, use an [AngularVelocity](angular-velocity.md) constraint. Alternatively, if you only need **initial** velocity, set the [AssemblyAngularVelocity](../../reference/engine/classes/BasePart.md) property directly on the assembly.



## Relativity

By default, torque is applied relative to [Attachment0](../../reference/engine/classes/Constraint.md). If the parent assembly rotates, the torque will change direction to match the adjusted orientation of the attachment.

If [RelativeTo](../../reference/engine/classes/Torque.md) is set to **World**, torque will be applied in world coordinates, independent of the parent or attachment orientations.

If [RelativeTo](../../reference/engine/classes/Torque.md) is set to **Attachment1**, torque will be applied relative to [Attachment1](../../reference/engine/classes/Constraint.md) and, if the attachment rotates, change to match its orientation.

<GridContainer numColumns="2">
  

    [Upstream media: Video showing RelativeTo set to Attachment0](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Torque-RelativeTo-Attachment0.mp4)

    
RelativeTo = **Attachment0**

  

  

    [Upstream media: Video showing RelativeTo set to World](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Torque-RelativeTo-World.mp4)

    
RelativeTo = **World**

  

</GridContainer>

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
