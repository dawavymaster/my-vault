---
title: Prismatic — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/prismatic.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/prismatic.md
license: CC-BY-4.0 prose; MIT code samples
---

# Prismatic

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/prismatic.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mechanical constraints, including [PrismaticConstraint](../../reference/engine/classes/PrismaticConstraint.md), see [Mechanical constraints](../mechanical-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



A [PrismaticConstraint](../../reference/engine/classes/PrismaticConstraint.md) creates a rigid joint between two attachments, allowing them to slide along one axis but not rotate. The constraint can also be [powered](#linear-power) for mechanisms like sliding doors and elevator platforms.

[Upstream media: Demo video of PrismaticConstraint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Prismatic-Demo.mp4)




Orientation of a prismatic's attachments affects how it will move. To ensure movement occurs along the desired axis, each attachment's [Axis](../../reference/engine/classes/Attachment.md), visualized by the yellow arrow, should point in the same direction.



## Linear power

If a prismatic's [ActuatorType](../../reference/engine/classes/PrismaticConstraint.md) is set to [Motor](../../reference/engine/enums/ActuatorType.md), it attempts to translate the attachments with the goal of reaching [Velocity](../../reference/engine/classes/PrismaticConstraint.md). You can further control this translation through both [MotorMaxAcceleration](../../reference/engine/classes/PrismaticConstraint.md) and [MotorMaxForce](../../reference/engine/classes/PrismaticConstraint.md).

If a prismatic's [ActuatorType](../../reference/engine/classes/PrismaticConstraint.md) is set to [Servo](../../reference/engine/enums/ActuatorType.md), it attempts to translate the attachments to a set separation specified by [TargetPosition](../../reference/engine/classes/PrismaticConstraint.md). This translation is controlled by [Speed](../../reference/engine/classes/PrismaticConstraint.md), [LinearResponsiveness](../../reference/engine/classes/PrismaticConstraint.md), and [ServoMaxForce](../../reference/engine/classes/PrismaticConstraint.md).

<GridContainer numColumns="2">
  

    [Upstream media: Video showing linear power configured for motor behavior](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Prismatic-ActuatorType-Motor.mp4)

    
ActuatorType = **Motor**

  

  

    [Upstream media: Video showing linear power configured for servo behavior](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Prismatic-ActuatorType-Servo.mp4)

    
ActuatorType = **Servo**

  

</GridContainer>

## Limits

You can set limits to restrict the sliding range a prismatic. Enabling the [LimitsEnabled](../../reference/engine/classes/PrismaticConstraint.md) property exposes the [LowerLimit](../../reference/engine/classes/PrismaticConstraint.md) and [UpperLimit](../../reference/engine/classes/PrismaticConstraint.md) values, as well as [Restitution](../../reference/engine/classes/PrismaticConstraint.md) which defines the elasticity of the attachments when they reach either limit.

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
