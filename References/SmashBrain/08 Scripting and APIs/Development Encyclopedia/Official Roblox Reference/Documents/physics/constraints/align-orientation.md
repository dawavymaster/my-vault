---
title: AlignOrientation — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/align-orientation.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/align-orientation.md
license: CC-BY-4.0 prose; MIT code samples
---

# AlignOrientation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/align-orientation.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mover constraints, including [AlignOrientation](../../reference/engine/classes/AlignOrientation.md), see [mover constraints](../mover-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



The [AlignOrientation](../../reference/engine/classes/AlignOrientation.md) constraint applies torque to align two attachments, or to align one attachment with a goal orientation. As indicated by the name, it only affects the **orientation** of the attachments, not their position (to align attachments **positionally**, see [AlignPosition](https://create.roblox.com/docs/physics/constraints/align-position.md%29).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/AlignOrientation-Demo.mp4)




By default, the constraint only applies torque to [Attachment0](../../reference/engine/classes/Constraint.md), although this behavior can be controlled through the constraint's [reactionary torque](#reactionary-torque).



## Affected axes

The axes affected by torque are controlled through the constraint's [AlignType](../../reference/engine/classes/AlignOrientation.md) property. When set to [AllAxes](../../reference/engine/enums/AlignType.md) (default), the constraint will apply torque about all 3 axes to achieve alignment. When set to [PrimaryAxisParallel](../../reference/engine/enums/AlignType.md), [PrimaryAxisPerpendicular](../../reference/engine/enums/AlignType.md), or [PrimaryAxisLookAt](../../reference/engine/enums/AlignType.md), torque will only occur when the **primary** axes become misaligned.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/AlignOrientation-AlignType.mp4)




## Torque magnitude

You can configure the [AlignOrientation](../../reference/engine/classes/AlignOrientation.md) constraint to apply the maximum torque that constraints allow through the [RigidityEnabled](../../reference/engine/classes/AlignOrientation.md) property. When `true`, the physics solver reacts as quickly as possible to complete the alignment. When `false`, the torque is determined by [MaxTorque](../../reference/engine/classes/AlignOrientation.md), [MaxAngularVelocity](../../reference/engine/classes/AlignOrientation.md), and [Responsiveness](../../reference/engine/classes/AlignOrientation.md).



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/AlignOrientation-RigidityEnabled.mp4)




## Reactionary torque

By default, the constraint only applies torque to [Attachment0](../../reference/engine/classes/Constraint.md) while [Attachment1](../../reference/engine/classes/Constraint.md) remains unaffected. If desired, torque can be applied to **both** attachments in **equal and opposite directions** by enabling [ReactionTorqueEnabled](../../reference/engine/classes/AlignOrientation.md).

## Attachment mode

The [Mode](../../reference/engine/classes/AlignOrientation.md) property specifies whether the constraint uses **one** or **two** attachments in calculating its goal. By default, this is [TwoAttachment](../../reference/engine/enums/OrientationAlignmentMode.md), meaning that the constraint attempts to match the orientation of [Attachment0](../../reference/engine/classes/Constraint.md) with the orientation of [Attachment1](../../reference/engine/classes/Constraint.md), disregarding [CFrame](../../reference/engine/classes/AlignOrientation.md), [PrimaryAxis](../../reference/engine/classes/AlignOrientation.md), and [SecondaryAxis](../../reference/engine/classes/AlignOrientation.md).

If set to [OneAttachment](../../reference/engine/enums/OrientationAlignmentMode.md), the constraint disregards [Attachment1](../../reference/engine/classes/Constraint.md) and attempts to match the orientation of [Attachment0](../../reference/engine/classes/Constraint.md) with the orientation of [CFrame](../../reference/engine/classes/AlignOrientation.md), or match the attachment's [Axis](../../reference/engine/classes/Attachment.md) and [SecondaryAxis](../../reference/engine/classes/Attachment.md) with the constraint's [PrimaryAxis](../../reference/engine/classes/AlignOrientation.md) and [SecondaryAxis](../../reference/engine/classes/AlignOrientation.md) properties respectively.

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
