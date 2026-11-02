---
title: CylindricalConstraint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CylindricalConstraint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CylindricalConstraint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CylindricalConstraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CylindricalConstraint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Constrains two attachments on two parts to have a relative linear and
rotational motion.


A **CylindricalConstraint** allows its attachments to slide along one axis and
rotate about another axis. It can be thought of like a combination of a
[PrismaticConstraint](PrismaticConstraint.md) and a [HingeConstraint](HingeConstraint.md). The sliding axis is
determined by the **X** axis of the constraint's
[Attachment0](Constraint.md). The rotation axis is centered at
the constraint's [Attachment1](Constraint.md) and is angled off
of the sliding constraint by the constraint's
[InclinationAngle](CylindricalConstraint.md).

This constraint, along with a [SpringConstraint](SpringConstraint.md), is ideal for building
vehicle suspension.

Note that if this constraint attaches one part (**A**) to another part (**B**)
that is anchored or connected to an anchored part (**Z**), part **A** will not
be locally simulated when interacting with a player.

When configuring this constraint, it may be helpful to study
[Roblox Units](../../../physics/units.md) to understand how Roblox units
compare to metric units.

#### Angular Power

If a cylindrical's
[AngularActuatorType](CylindricalConstraint.md) is set
to [Motor](../enums/ActuatorType.md), it attempts to rotate the attachments with the
goal of reaching its
[AngularVelocity](CylindricalConstraint.md). You can further
control this rotation through both
[MotorMaxAngularAcceleration](CylindricalConstraint.md)
and [MotorMaxTorque](CylindricalConstraint.md). If a
cylindrical's
[AngularActuatorType](CylindricalConstraint.md) is set
to [Servo](../enums/ActuatorType.md), it attempts to rotate to an angle specified by
[TargetAngle](CylindricalConstraint.md). This rotation is
controlled by [AngularSpeed](CylindricalConstraint.md),
[AngularResponsiveness](CylindricalConstraint.md), and
[ServoMaxTorque](CylindricalConstraint.md).

#### Linear Power

If a cylindrical's [ActuatorType](CylindricalConstraint.md) is set to
[Motor](../enums/ActuatorType.md), it attempts to translate the attachments with the
goal of reaching [Velocity](CylindricalConstraint.md). You can further
control this translation through both
[MotorMaxAcceleration](CylindricalConstraint.md) and
[MotorMaxForce](CylindricalConstraint.md). If a cylindrical's
[ActuatorType](CylindricalConstraint.md) is set to
[Servo](../enums/ActuatorType.md), it attempts to translate the attachments to a set
separation specified by [TargetPosition](CylindricalConstraint.md). This
translation is controlled by [Speed](CylindricalConstraint.md),
[LinearResponsiveness](CylindricalConstraint.md), and
[ServoMaxForce](CylindricalConstraint.md).

#### Limits

You can set limits to restrict both the **sliding range** and **rotation** of
a cylindrical constraint. Enabling the
[LimitsEnabled](CylindricalConstraint.md) property exposes the
[LowerLimit](CylindricalConstraint.md) and
[UpperLimit](CylindricalConstraint.md) values, as well as
[Restitution](CylindricalConstraint.md) which defines the elasticity of the
attachments when they reach either limit. Enabling the
[AngularLimitsEnabled](CylindricalConstraint.md)
property exposes the [LowerAngle](CylindricalConstraint.md) and
[UpperAngle](CylindricalConstraint.md) limits, as well as
[AngularRestitution](CylindricalConstraint.md) which
defines the elasticity of the attachments when they reach either limit.

#### Inclination Angle

[InclinationAngle](CylindricalConstraint.md) defines the
direction of the rotation axis as an angle from the **X** axis in the **XY**
plane of [Attachment0](Constraint.md), from
-180&nbsp;to&nbsp;180. This lets you tilt the rotating element without
changing the sliding axis.


**Inherits:** [SlidingBallConstraint](SlidingBallConstraint.md)

**Memory Category:** BaseParts

## Properties

### CylindricalConstraint.AngularActuatorType

Type of angular actuator.


If a cylindrical's
[AngularActuatorType](CylindricalConstraint.md) is
set to [Motor](../enums/ActuatorType.md), it attempts to rotate the attachments
with the goal of reaching its
[AngularVelocity](CylindricalConstraint.md). You can
further control this rotation through both
[MotorMaxAngularAcceleration](CylindricalConstraint.md)
and [MotorMaxTorque](CylindricalConstraint.md).

If a cylindrical's
[AngularActuatorType](CylindricalConstraint.md) is
set to [Servo](../enums/ActuatorType.md), it attempts to rotate to an angle
specified by [TargetAngle](CylindricalConstraint.md). This
rotation is controlled by
[AngularSpeed](CylindricalConstraint.md),
[AngularResponsiveness](CylindricalConstraint.md),
and [ServoMaxTorque](CylindricalConstraint.md).


**Type:** ActuatorType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Cylinder

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### CylindricalConstraint.AngularLimitsEnabled

Enables the angular limits around the rotation axis.


Enables the angular limits around the rotation axis.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Cylinder

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### CylindricalConstraint.AngularResponsiveness

Specifies the sharpness of the angular servo motor in reaching the
[TargetAngle](CylindricalConstraint.md).


This property specifies the sharpness of the angular servo motor in
reaching the [TargetAngle](CylindricalConstraint.md), when
[AngularActuatorType](CylindricalConstraint.md) is
set to [Servo](../enums/ActuatorType.md). Larger values correspond to a faster
response and smaller values results in more damping and a slower response.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AngularServo

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### CylindricalConstraint.AngularRestitution

Restitution of the two limits, or how elastic they are.


Restitution of the two limits, or how elastic they are. Constrained
between 0 and 1.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AngularLimits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### CylindricalConstraint.AngularSpeed

Target angular speed. This value is unsigned as the servo will always move
toward its target. In radians per second.


Target angular speed. This value is unsigned as the servo will always move
toward its target. In radians per second.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AngularServo

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### CylindricalConstraint.AngularVelocity

The target angular velocity of the motor in radians per second around the
rotation axis.


The target angular velocity of the motor in radians per second around the
rotation axis.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AngularMotor

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### CylindricalConstraint.CurrentAngle

Signed angle (in degrees) between the reference axis and the secondary
axis of [Attachment1](Constraint.md) around the rotation
axis.


Signed angle (in degrees) between the reference axis and the secondary
axis of [Attachment1](Constraint.md) around the rotation
axis. Valid range between -180 and 180.


**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Derived

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### CylindricalConstraint.InclinationAngle

Direction of the rotation axis as an angle from the **X** axis in the
**XY** plane of [Attachment0](Constraint.md).


Direction of the rotation axis as an angle from the **X** axis in the
**XY** plane of [Attachment0](Constraint.md). Valid range
between -180 and 180.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Cylinder

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### CylindricalConstraint.LowerAngle

Lower limit for the angle (in degrees) between the reference axis and the
SecondaryAxis of [Attachment1](Constraint.md) around the
rotation axis.


Lower limit for the angle (in degrees) between the reference axis and the
SecondaryAxis of [Attachment1](Constraint.md) around the
rotation axis. Valid range between -180 and 180.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AngularLimits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### CylindricalConstraint.MotorMaxAngularAcceleration

The maximum angular acceleration of the motor in radians per second
squared.


The maximum angular acceleration of the motor in radians per second
squared.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AngularMotor

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### CylindricalConstraint.MotorMaxTorque

The maximum torque the motor can apply to achieve the target angular
velocity.


The maximum torque the motor can apply to achieve the target angular
velocity. Units are mass&nbsp;&times;&nbsp;studs&sup2;/second&sup2;.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AngularMotor

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### CylindricalConstraint.RotationAxisVisible

Enable the visibility of the rotation axis.


Enable the visibility of the rotation axis.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### CylindricalConstraint.ServoMaxTorque

Maximum torque the servo motor can apply.


Maximum torque the servo motor can apply. Units are
mass&nbsp;&times;&nbsp;studs&sup2;/second&sup2;.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AngularServo

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### CylindricalConstraint.SoftlockAngularServoUponReachingTarget

**Type:** boolean

**Tags:** ["Deprecated"]

**Deprecation Message:** This property should not be used in new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AngularServo

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### CylindricalConstraint.TargetAngle

Target angle (in degrees) between the reference axis and the secondary
axis of [Attachment1](Constraint.md) around the rotation
axis.


Target angle (in degrees) between the reference axis and the secondary
axis of [Attachment1](Constraint.md) around the rotation
axis. Valid range between -180 and 180.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AngularServo

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### CylindricalConstraint.UpperAngle

Upper limit for the angle (in degrees) between the reference axis and the
secondary axis of [Attachment1](Constraint.md) around the
rotation axis.


Upper limit for the angle (in degrees) between the reference axis and the
secondary axis of [Attachment1](Constraint.md) around the
rotation axis. Valid range between -180 and 180.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AngularLimits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### CylindricalConstraint.WorldRotationAxis

The unit vector direction of the rotation axis in world coordinates.


The unit vector direction of the rotation axis in world coordinates.


**Type:** Vector3

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Derived

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#cylindricalconstraint) — 11 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
