---
title: AngularVelocity — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/angular-velocity.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/angular-velocity.md
license: CC-BY-4.0 prose; MIT code samples
---

# AngularVelocity

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/angular-velocity.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mover constraints, including [AngularVelocity](../../reference/engine/classes/AngularVelocity.md), see [mover constraints](../mover-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



An [AngularVelocity](../../reference/engine/classes/AngularVelocity.md) constraint applies torque on an assembly to maintain a constant angular velocity.

[Upstream media: Demo video of AngularVelocity constraint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/AngularVelocity-Demo.mp4)




The [AngularVelocity](../../reference/engine/classes/AngularVelocity.md) constraint applies torque that attempts to maintain a **constant** angular velocity. If you want to control the amount of torque applied, use a [Torque](torque.md) constraint. Alternatively, if you only need **initial** angular velocity, set the [AssemblyAngularVelocity](../../reference/engine/classes/BasePart.md) method directly on the assembly.



## Relativity

Application of velocity can be controlled through the constraint's [RelativeTo](../../reference/engine/classes/AngularVelocity.md) property. If set to [World](../../reference/engine/enums/ActuatorRelativeTo.md), the angular velocity vector is used as is. If set to [Attachment1](../../reference/engine/enums/ActuatorRelativeTo.md) and the constraint's [Attachment1](../../reference/engine/classes/Constraint.md) property is set to another attachment, the angular velocity will be affected by that of the other attachment as seen by how the upper-left red part's velocity affects the attached blue part's velocity.

<GridContainer numColumns="2">
  

    [Upstream media: Video showing relative behavior set to world space](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/AngularVelocity-RelativeTo-World.mp4)

    
RelativeTo = **World**

  

  

    [Upstream media: Video showing relative behavior set to Attachment1](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/AngularVelocity-RelativeTo-Attachment1.mp4)

    
RelativeTo = **Attachment1**

  

</GridContainer>



Setting [RelativeTo](../../reference/engine/classes/AngularVelocity.md) to [Attachment1](../../reference/engine/enums/ActuatorRelativeTo.md) also exposes the [ReactionTorqueEnabled](../../reference/engine/classes/AngularVelocity.md) property.

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
