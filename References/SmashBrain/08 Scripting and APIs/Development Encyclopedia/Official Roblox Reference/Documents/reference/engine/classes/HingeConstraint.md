---
title: HingeConstraint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/HingeConstraint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HingeConstraint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HingeConstraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HingeConstraint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Constrains its attachments to rotate about a single axis.


A **HingeConstraint** allows two [Attachments](Attachment.md) to rotate
about one axis, constraining the two [Attachments](Attachment.md) so that
they both occupy the same position and that their **X** axes point in the same
direction.

Note that if this constraint attaches one part (**A**) to another part (**B**)
that is anchored or connected to an anchored part (**Z**), part **A** will not
be locally simulated when interacting with a player.

When configuring this constraint, it may be helpful to study
[Roblox Units](../../../physics/units.md) to understand how Roblox units
compare to metric units.

#### Angular Power

Hinges can be configured to actuate rotation. If a hinge's
[ActuatorType](HingeConstraint.md) is set to
[Motor](../enums/ActuatorType.md), it attempts to rotate the attachments with the goal
of reaching its [AngularVelocity](HingeConstraint.md). You
can further control this rotation through both
[MotorMaxAcceleration](HingeConstraint.md) and
[MotorMaxTorque](HingeConstraint.md). If a hinge's
[ActuatorType](HingeConstraint.md) is set to
[Servo](../enums/ActuatorType.md), it attempts to rotate to an angle specified by
[TargetAngle](HingeConstraint.md). This rotation is controlled
by both [AngularSpeed](HingeConstraint.md) and
[ServoMaxTorque](HingeConstraint.md).

#### Limits

You can set limits to restrict the rotation of a hinge, useful for mechanisms
like doors which should only swing open or closed within a set range. Enabling
the [LimitsEnabled](HingeConstraint.md) property exposes the
[LowerAngle](HingeConstraint.md) and
[UpperAngle](HingeConstraint.md) limits, as well as
[Restitution](HingeConstraint.md) which defines the elasticity
of the attachments when they reach either limit.


**Inherits:** [Constraint](Constraint.md)

**Memory Category:** BaseParts

## Properties

### HingeConstraint.ActuatorType

Sets whether the rotation of the [HingeConstraint](HingeConstraint.md) is actuated and,
if so, what kind of actuation it uses.


Sets whether the rotation of the [HingeConstraint](HingeConstraint.md) is actuated and,
if so, what kind of actuation.

- If [ActuatorType](HingeConstraint.md) is set to
  [Motor](../enums/ActuatorType.md), the hinge will attempt to rotate the
  attachments with the goal of reaching
  [AngularVelocity](HingeConstraint.md). This rotation
  is limited by both
  [MotorMaxAcceleration](HingeConstraint.md) and
  [MotorMaxTorque](HingeConstraint.md).
- If [ActuatorType](HingeConstraint.md) is set to
  [Servo](../enums/ActuatorType.md), the hinge will attempt to rotate to an angle
  specified by [TargetAngle](HingeConstraint.md). This
  rotation is limited by both
  [AngularSpeed](HingeConstraint.md) and
  [ServoMaxTorque](HingeConstraint.md).

Note that both actuated and free spinning rotation can be limited by
setting [LimitsEnabled](HingeConstraint.md) to true.


**Type:** ActuatorType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Hinge

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### HingeConstraint.AngularResponsiveness

Specifies the sharpness of the servo motor in reaching the
[TargetAngle](HingeConstraint.md).


This property specifies the sharpness of the servo motor in reaching the
[TargetAngle](HingeConstraint.md), when
[ActuatorType](HingeConstraint.md) is set to
[Servo](../enums/ActuatorType.md). Larger values correspond to a faster response
and smaller values results in more damping and a slower response.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Servo

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### HingeConstraint.AngularSpeed

The desired angular speed a [HingeConstraint](HingeConstraint.md) with
[ActuatorType](HingeConstraint.md) set to
[Servo](../enums/ActuatorType.md) will attempt to maintain while rotating towards
its [TargetAngle](HingeConstraint.md). Measured in
radians/second.


The desired angular speed a [HingeConstraint](HingeConstraint.md) with
[ActuatorType](HingeConstraint.md) set to
[Servo](../enums/ActuatorType.md) will attempt to maintain while rotating towards
its [TargetAngle](HingeConstraint.md). Measured in
radians/second.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Servo

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### HingeConstraint.AngularVelocity

The angular velocity a [HingeConstraint](HingeConstraint.md) with
[ActuatorType](HingeConstraint.md) set to
[Motor](../enums/ActuatorType.md) will attempt to achieve. Measured in
radians/second.


The angular velocity a [HingeConstraint](HingeConstraint.md) with
[ActuatorType](HingeConstraint.md) set to
[Motor](../enums/ActuatorType.md) will attempt to achieve. Measured in
radians/second.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Motor

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### HingeConstraint.CurrentAngle

The current angle of the [HingeConstraint](HingeConstraint.md).


The current angle of the [HingeConstraint](HingeConstraint.md). This angle is calculated
by measuring the angle separation of the **Y** axes of the
[Attachments](Attachment.md).


**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Derived

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### HingeConstraint.LimitsEnabled

Sets whether the [HingeConstraint](HingeConstraint.md) will limit the range of rotation.


Sets whether the [HingeConstraint](HingeConstraint.md) will limit the range of rotation.
If enabled, the constraint will only allow the
[CurrentAngle](HingeConstraint.md) to be between
[LowerAngle](HingeConstraint.md) and
[UpperAngle](HingeConstraint.md). If the [Attachment](Attachment.md)
reach the end of the limited range of rotation then they will stop
rotating. If [Restitution](HingeConstraint.md) is greater
than 0 then the attachments will bounce when they hit the ends of the
limited range.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Hinge

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### HingeConstraint.LowerAngle

The minimum rotation angle the [HingeConstraint](HingeConstraint.md) will allow if
[LimitsEnabled](HingeConstraint.md) is true.


The minimum rotation angle the [HingeConstraint](HingeConstraint.md) will allow if
[LimitsEnabled](HingeConstraint.md) is true. Measured in
degrees.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### HingeConstraint.MotorMaxAcceleration

The maximum angular acceleration a [HingeConstraint](HingeConstraint.md) with
[ActuatorType](HingeConstraint.md) set to
[Motor](../enums/ActuatorType.md) can apply to achieve its
[AngularVelocity](HingeConstraint.md). Measured in
radians/second&sup2;.


The maximum angular acceleration a [HingeConstraint](HingeConstraint.md) with
[ActuatorType](HingeConstraint.md) set to
[Motor](../enums/ActuatorType.md) can apply to achieve its
[AngularVelocity](HingeConstraint.md). Measured in
radians/second&sup2;.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Motor

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### HingeConstraint.MotorMaxTorque

The maximum torque a [HingeConstraint](HingeConstraint.md) with
[ActuatorType](HingeConstraint.md) set to
[Motor](../enums/ActuatorType.md) can apply when trying to reach its desired
[AngularVelocity](HingeConstraint.md).


The maximum torque a [HingeConstraint](HingeConstraint.md) with
[ActuatorType](HingeConstraint.md) set to
[Motor](../enums/ActuatorType.md) can apply when trying to reach its desired
[AngularVelocity](HingeConstraint.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Motor

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### HingeConstraint.Radius

The visualized radius of the [HingeConstraint](HingeConstraint.md).


The visualized radius of the [HingeConstraint](HingeConstraint.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### HingeConstraint.Restitution

How elastic [Attachment](Attachment.md) connected by a [HingeConstraint](HingeConstraint.md) will
be when they reach the end of the range when
[LimitsEnabled](HingeConstraint.md) is true. Constrained
between 0 and 1.


How elastic [Attachment](Attachment.md) connected by a [HingeConstraint](HingeConstraint.md) will
be when they reach the end of the range when
[LimitsEnabled](HingeConstraint.md) is true. Constrained
between 0 and 1.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### HingeConstraint.ServoMaxTorque

The maximum torque a [HingeConstraint](HingeConstraint.md) with
[ActuatorType](HingeConstraint.md) set to
[Servo](../enums/ActuatorType.md) can apply when trying to reach its desired
[TargetAngle](HingeConstraint.md).


The maximum torque a [HingeConstraint](HingeConstraint.md) with
[ActuatorType](HingeConstraint.md) set to
[Servo](../enums/ActuatorType.md) can apply when trying to reach its desired
[TargetAngle](HingeConstraint.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Servo

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### HingeConstraint.SoftlockServoUponReachingTarget

**Type:** boolean

**Tags:** ["Deprecated"]

**Deprecation Message:** This property should not be used in new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Servo

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### HingeConstraint.TargetAngle

The target angle a [HingeConstraint](HingeConstraint.md) will attempt to rotate to if
its [ActuatorType](HingeConstraint.md) is set to
[Servo](../enums/ActuatorType.md). Measured in degrees.


The target angle a [HingeConstraint](HingeConstraint.md) will attempt to rotate to if
its [ActuatorType](HingeConstraint.md) is set to
[Servo](../enums/ActuatorType.md). Measured in degrees.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Servo

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### HingeConstraint.UpperAngle

The maximum rotation angle the [HingeConstraint](HingeConstraint.md) will allow if
[LimitsEnabled](HingeConstraint.md) is true.


The maximum rotation angle the [HingeConstraint](HingeConstraint.md) will allow if
[LimitsEnabled](HingeConstraint.md) is true. Measured in
degrees.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#hingeconstraint) — 13 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
