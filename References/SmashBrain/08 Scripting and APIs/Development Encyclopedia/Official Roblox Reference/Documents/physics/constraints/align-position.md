---
title: AlignPosition — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/align-position.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/align-position.md
license: CC-BY-4.0 prose; MIT code samples
---

# AlignPosition

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/align-position.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mover constraints, including [AlignPosition](../../reference/engine/classes/AlignPosition.md), see [mover constraints](../mover-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



An [AlignPosition](../../reference/engine/classes/AlignPosition.md) constraint applies force to move two attachments together, or to move one attachment to a goal position. As indicated by the name, it only affects the **position** of the attachments, not their orientation (to align attachments by **orientation**, see [AlignOrientation](https://create.roblox.com/docs/physics/constraints/align-orientation.md%29).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/AlignPosition-Demo.mp4)




By default, the constraint only applies force to [Attachment0](../../reference/engine/classes/Constraint.md), although this behavior can be controlled through the constraint's [reactionary force](#reactionary-force).



## Force location

By default, force is applied to the parent of [Attachment0](../../reference/engine/classes/Constraint.md) at that attachment's location, meaning that if the parent's center of mass is not aligned with the direction of the force, torque will be applied as well as force. Alternatively, force can be applied to the parents' center of mass by toggling on [ApplyAtCenterOfMass](../../reference/engine/classes/AlignPosition.md).

## Force magnitude

You can configure the [AlignPosition](../../reference/engine/classes/AlignPosition.md) constraint to apply the maximum force that constraints allow through the [RigidityEnabled](../../reference/engine/classes/AlignPosition.md) property. When `true`, the physics solver reacts as quickly as possible to complete the alignment. When `false`, the force is determined by [MaxForce](../../reference/engine/classes/AlignPosition.md), [MaxVelocity](../../reference/engine/classes/AlignPosition.md), and [Responsiveness](../../reference/engine/classes/AlignPosition.md).

## Reactionary force

By default, the constraint only applies force to [Attachment0](../../reference/engine/classes/Constraint.md) while [Attachment1](../../reference/engine/classes/Constraint.md) remains unaffected. If desired, force can be applied to **both** attachments in **equal and opposite directions** by enabling [ReactionForceEnabled](../../reference/engine/classes/AlignPosition.md).



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/AlignPosition-ReactionForceEnabled.mp4)




## Attachment mode

The [Mode](../../reference/engine/classes/AlignPosition.md) property specifies whether the constraint uses **one** or **two** attachments in calculating its goal. By default, this is [TwoAttachment](../../reference/engine/enums/PositionAlignmentMode.md), meaning that the constraint disregards [Position](../../reference/engine/classes/AlignPosition.md) and attempts to move [Attachment0](../../reference/engine/classes/Constraint.md) to the position of [Attachment1](../../reference/engine/classes/Constraint.md). If set to [OneAttachment](../../reference/engine/enums/PositionAlignmentMode.md), the constraint disregards [Attachment1](../../reference/engine/classes/Constraint.md) and attempts to move [Attachment0](../../reference/engine/classes/Constraint.md) to [Position](../../reference/engine/classes/AlignPosition.md).

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
