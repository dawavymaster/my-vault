---
title: Cylindrical — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/cylindrical.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/cylindrical.md
license: CC-BY-4.0 prose; MIT code samples
---

# Cylindrical

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/cylindrical.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mechanical constraints, including [CylindricalConstraint](../../reference/engine/classes/CylindricalConstraint.md), see [Mechanical constraints](../mechanical-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



A [CylindricalConstraint](../../reference/engine/classes/CylindricalConstraint.md) allows its attachments to slide along one axis and rotate about another axis. This constraint, along with a
[SpringConstraint](spring.md), is ideal for building vehicle suspensions where the wheel shock can slide up and down while the wheel itself spins. This constraint can also be powered in both an [angular](#angular-power) and [linear](#linear-power) manner.

[Upstream media: Demo video of CylindricalConstraint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Cylindrical-Demo.mp4)




Orientation of the attachments affects how the cylindrical aspect will rotate. To ensure rotation occurs around the desired axis, each attachment's [Axis](../../reference/engine/classes/Attachment.md) and [SecondaryAxis](../../reference/engine/classes/Attachment.md), visualized by the yellow and orange arrows, should point in the same direction.



## Angular power

If a cylindrical's [AngularActuatorType](../../reference/engine/classes/CylindricalConstraint.md) is set to [Motor](../../reference/engine/enums/ActuatorType.md), it attempts to rotate the attachments with the goal of reaching its [AngularVelocity](../../reference/engine/classes/CylindricalConstraint.md). You can further control this rotation through both [MotorMaxAngularAcceleration](../../reference/engine/classes/CylindricalConstraint.md) and [MotorMaxTorque](../../reference/engine/classes/CylindricalConstraint.md).

If a cylindrical's [AngularActuatorType](../../reference/engine/classes/CylindricalConstraint.md) is set to [Servo](../../reference/engine/enums/ActuatorType.md), it attempts to rotate to an angle specified by [TargetAngle](../../reference/engine/classes/CylindricalConstraint.md). This rotation is controlled by [AngularSpeed](../../reference/engine/classes/CylindricalConstraint.md), [AngularResponsiveness](../../reference/engine/classes/CylindricalConstraint.md), and [ServoMaxTorque](../../reference/engine/classes/CylindricalConstraint.md).

## Linear power

If a cylindrical's [ActuatorType](../../reference/engine/classes/CylindricalConstraint.md) is set to [Motor](../../reference/engine/enums/ActuatorType.md), it attempts to translate the attachments with the goal of reaching [Velocity](../../reference/engine/classes/CylindricalConstraint.md). You can further control this translation through both [MotorMaxAcceleration](../../reference/engine/classes/CylindricalConstraint.md) and [MotorMaxForce](../../reference/engine/classes/CylindricalConstraint.md).

If a cylindrical's [ActuatorType](../../reference/engine/classes/CylindricalConstraint.md) is set to [Servo](../../reference/engine/enums/ActuatorType.md), it attempts to translate the attachments to a set separation specified by [TargetPosition](../../reference/engine/classes/CylindricalConstraint.md). This translation is controlled by [Speed](../../reference/engine/classes/CylindricalConstraint.md), [LinearResponsiveness](../../reference/engine/classes/CylindricalConstraint.md), and [ServoMaxForce](../../reference/engine/classes/CylindricalConstraint.md).

## Limits

You can set limits to restrict both the **sliding range** and **rotation** of a cylindrical constraint.

Enabling the [LimitsEnabled](../../reference/engine/classes/CylindricalConstraint.md) property exposes the [LowerLimit](../../reference/engine/classes/CylindricalConstraint.md) and [UpperLimit](../../reference/engine/classes/CylindricalConstraint.md) values, as well as [Restitution](../../reference/engine/classes/CylindricalConstraint.md) which defines the elasticity of the attachments when they reach either limit.

Enabling the [AngularLimitsEnabled](../../reference/engine/classes/CylindricalConstraint.md) property exposes the [LowerAngle](../../reference/engine/classes/CylindricalConstraint.md) and [UpperAngle](../../reference/engine/classes/CylindricalConstraint.md) limits, as well as [AngularRestitution](../../reference/engine/classes/CylindricalConstraint.md) which defines the elasticity of the attachments when they reach either limit.

<GridContainer numColumns="2">
  

    [Upstream media: Video showing effect of LimitsEnabled set to true](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Cylindrical-Limits-Linear.mp4)

    
LimitsEnabled = **true**

  

  

    [Upstream media: Video showing effect of AngularLimitsEnabled set to true](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Cylindrical-Limits-Angular.mp4)

    
AngularLimitsEnabled = **true**

  

</GridContainer>

## Inclination angle

[InclinationAngle](../../reference/engine/classes/CylindricalConstraint.md) defines the direction of the rotation axis as an angle from the **X** axis in the **X**/**Y** plane of [Attachment0](../../reference/engine/classes/Constraint.md), from -180 to 180. This lets you tilt the rotating element without changing the sliding axis.

<GridContainer numColumns="2">
  

    [Upstream media: Video showing InclinationAngle set to 90](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Cylindrical-InclinationAngle-90.mp4)

    
InclinationAngle = **90**

  

  

    [Upstream media: Video showing InclinationAngle set to 30](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Cylindrical-InclinationAngle-30.mp4)

    
InclinationAngle = **30**

  

</GridContainer>

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
