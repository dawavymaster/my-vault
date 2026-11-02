---
title: Hinge — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/hinge.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/hinge.md
license: CC-BY-4.0 prose; MIT code samples
---

# Hinge

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/hinge.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mechanical constraints, including [HingeConstraint](../../reference/engine/classes/HingeConstraint.md), see [Mechanical constraints](../mechanical-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



A [HingeConstraint](../../reference/engine/classes/HingeConstraint.md)
allows its two attachments to rotate about one axis, forcing them into
the same position and **X** axis alignment. This constraint can also be
powered to behave like a [motor](#angular-power) or [servo](#angular-power), and you can set limits to restrict the hinge's rotational range.

[Upstream media: Demo video of HingeConstraint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Hinge-Demo.mp4)




Orientation of a hinge's attachments affects how it rotates. To ensure rotation occurs around the desired axis, each attachment's [Axis](../../reference/engine/classes/Attachment.md), visualized by the yellow arrow, should point in the same direction.



### Angular power

If a hinge's [ActuatorType](../../reference/engine/classes/HingeConstraint.md) is set to [Motor](../../reference/engine/enums/ActuatorType.md), it attempts to rotate the attachments with the goal of reaching its [AngularVelocity](../../reference/engine/classes/HingeConstraint.md). You can further control this rotation through both [MotorMaxAcceleration](../../reference/engine/classes/HingeConstraint.md) and [MotorMaxTorque](../../reference/engine/classes/HingeConstraint.md).

If a hinge's [ActuatorType](../../reference/engine/classes/HingeConstraint.md) is set to [Servo](../../reference/engine/enums/ActuatorType.md), it attempts to rotate to an angle specified by [TargetAngle](../../reference/engine/classes/HingeConstraint.md). This rotation is controlled by both [AngularSpeed](../../reference/engine/classes/HingeConstraint.md) and [ServoMaxTorque](../../reference/engine/classes/HingeConstraint.md).

<GridContainer numColumns="2">
  

    [Upstream media: Video showing angular power configured for motor behavior](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Hinge-ActuatorType-Motor.mp4)

    
ActuatorType = **Motor**

  

  

    [Upstream media: Video showing angular power configured for servo behavior](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Hinge-ActuatorType-Servo.mp4)

    
ActuatorType = **Servo**

  

</GridContainer>

### Limits

You can set limits to restrict the rotation of a hinge, useful for mechanisms like doors which should only swing open or closed within a set range. Enabling the [LimitsEnabled](../../reference/engine/classes/HingeConstraint.md) property exposes the [LowerAngle](../../reference/engine/classes/HingeConstraint.md) and [UpperAngle](../../reference/engine/classes/HingeConstraint.md) limits, as well as [Restitution](../../reference/engine/classes/HingeConstraint.md) which defines the elasticity of the attachments when they reach either limit.

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
