---
title: SlidingBallConstraint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SlidingBallConstraint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SlidingBallConstraint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SlidingBallConstraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SlidingBallConstraint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The base class for constraints that allow their attachments to slide along an
axis.


**SlidingBallConstraint** is the base class for constraints that allow their
attachments to slide along an axis, including [PrismaticConstraint](PrismaticConstraint.md) and
[CylindricalConstraint](CylindricalConstraint.md). The base class does not restrict rotation.
[PrismaticConstraint](PrismaticConstraint.md) prevents rotation, while
[CylindricalConstraint](CylindricalConstraint.md) allows rotation about an axis.

When configuring this constraint, it may be helpful to study
[Roblox Units](../../../physics/units.md) to understand how Roblox units
compare to metric units.

#### Linear Power

If this constraint's [ActuatorType](SlidingBallConstraint.md) is set to
[Motor](../enums/ActuatorType.md), it attempts to translate the attachments with the
goal of reaching [Velocity](SlidingBallConstraint.md). You can further
control this translation through both
[MotorMaxAcceleration](SlidingBallConstraint.md) and
[MotorMaxForce](SlidingBallConstraint.md).

If this constraint's [ActuatorType](SlidingBallConstraint.md) is set to
[Servo](../enums/ActuatorType.md), it attempts to translate the attachments to a set
separation specified by [TargetPosition](SlidingBallConstraint.md). This
translation is controlled by [Speed](SlidingBallConstraint.md),
[LinearResponsiveness](SlidingBallConstraint.md), and
[ServoMaxForce](SlidingBallConstraint.md).

#### Limits

You can set **limits** to restrict this constraint's sliding range. Enabling
the [LimitsEnabled](SlidingBallConstraint.md) property exposes the
[LowerLimit](SlidingBallConstraint.md) and
[UpperLimit](SlidingBallConstraint.md) values, as well as
[Restitution](SlidingBallConstraint.md) which defines the elasticity of the
attachments when they reach either limit.


**Inherits:** [Constraint](Constraint.md)

**Descendants:** [CylindricalConstraint](CylindricalConstraint.md), [PrismaticConstraint](PrismaticConstraint.md)

**Tags:** ["NotCreatable"]

**Memory Category:** BaseParts

## Properties

### SlidingBallConstraint.ActuatorType

Sets whether the translation of the [SlidingBallConstraint](SlidingBallConstraint.md) is
actuated and, if so, what kind of actuation.


Sets whether the translation of the [SlidingBallConstraint](SlidingBallConstraint.md) is
actuated and, if so, what kind of actuation.

- If [ActuatorType](SlidingBallConstraint.md) is set to
  [None](../enums/ActuatorType.md), the joint can slide freely.

- If [ActuatorType](SlidingBallConstraint.md) is set to
  [Motor](../enums/ActuatorType.md), it attempts to translate the attachments with
  the goal of reaching [Velocity](SlidingBallConstraint.md). You can
  further control this translation through both
  [MotorMaxAcceleration](SlidingBallConstraint.md) and
  [MotorMaxForce](SlidingBallConstraint.md).

- If this constraint's [ActuatorType](SlidingBallConstraint.md) is set
  to [Servo](../enums/ActuatorType.md), it attempts to translate the attachments
  to a set separation specified by
  [TargetPosition](SlidingBallConstraint.md). This translation is
  controlled by [Speed](SlidingBallConstraint.md),
  [LinearResponsiveness](SlidingBallConstraint.md), and
  [ServoMaxForce](SlidingBallConstraint.md).


**Type:** ActuatorType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Slider

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SlidingBallConstraint.CurrentPosition

The current offset between the constraint's
[Attachments](Attachment.md).


The current offset between the constraint's
[Attachments](Attachment.md).


**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Derived

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SlidingBallConstraint.LimitsEnabled

Sets whether the [SlidingBallConstraint](SlidingBallConstraint.md) will limit the range of
translation.


Sets whether the [SlidingBallConstraint](SlidingBallConstraint.md) will limit the range of
translation. If true, this property exposes the
[LowerLimit](SlidingBallConstraint.md) and
[UpperLimit](SlidingBallConstraint.md) values, as well as
[Restitution](SlidingBallConstraint.md) which defines the elasticity of
the attachments when they reach either limit.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Slider

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SlidingBallConstraint.LinearResponsiveness

Specifies the "sharpness" of the linear servo motor in reaching the
[TargetPosition](SlidingBallConstraint.md).


Specifies the "sharpness" of the linear servo motor in reaching the
[TargetPosition](SlidingBallConstraint.md) when the
derived classes' actuator type is set to [Servo](../enums/ActuatorType.md). Larger
values correspond to faster a response and smaller values results in more
damping and a slower response.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Servo

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SlidingBallConstraint.LowerLimit

The lower positional limit along the **X** axis of
[Attachment0](Constraint.md) if
[LimitsEnabled](SlidingBallConstraint.md) is true.


The lower positional limit along the **X** axis of
[Attachment0](Constraint.md) if
[LimitsEnabled](SlidingBallConstraint.md) is true.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SlidingBallConstraint.MotorMaxAcceleration

The constraint's maximum acceleration when
[ActuatorType](SlidingBallConstraint.md) is set to
[Motor](../enums/ActuatorType.md) as the constraint attempts to reach its desired
[Velocity](SlidingBallConstraint.md).


The constraint's maximum acceleration when
[ActuatorType](SlidingBallConstraint.md) is set to
[Motor](../enums/ActuatorType.md), as the constraint attempts to reach its desired
[Velocity](SlidingBallConstraint.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Motor

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SlidingBallConstraint.MotorMaxForce

The constraint's maximum force when
[ActuatorType](SlidingBallConstraint.md) is set to
[Motor](../enums/ActuatorType.md), as the constraint attempts to reach its desired
[Velocity](SlidingBallConstraint.md).


The constraint's maximum force when
[ActuatorType](SlidingBallConstraint.md) is set to
[Motor](../enums/ActuatorType.md), as the constraint attempts to reach its desired
[Velocity](SlidingBallConstraint.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Motor

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SlidingBallConstraint.Restitution

The elasticity of the constraint's [Attachments](Attachment.md) when
they reach the end of the range specified by
[UpperLimit](SlidingBallConstraint.md) and
[LowerLimit](SlidingBallConstraint.md), assuming
[LimitsEnabled](SlidingBallConstraint.md) is set to true.


The elasticity of the constraint's [Attachments](Attachment.md) when
they reach the end of the range specified by
[UpperLimit](SlidingBallConstraint.md) and
[LowerLimit](SlidingBallConstraint.md), assuming
[LimitsEnabled](SlidingBallConstraint.md) is set to true.
The valid range is between 0&ndash;1.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SlidingBallConstraint.ServoMaxForce

The constraint's maximum force when
[ActuatorType](SlidingBallConstraint.md) is set to
[Servo](../enums/ActuatorType.md), as the constraint attempts to reach its desired
[Speed](SlidingBallConstraint.md).


The constraint's maximum force when
[ActuatorType](SlidingBallConstraint.md) is set to
[Servo](../enums/ActuatorType.md), as the constraint attempts to reach its desired
[Speed](SlidingBallConstraint.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Servo

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SlidingBallConstraint.Size

The constraint's visualized size.


The constraint's visualized size.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SlidingBallConstraint.SoftlockServoUponReachingTarget

**Type:** boolean

**Tags:** ["Deprecated"]

**Deprecation Message:** This property should not be used in new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Servo

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SlidingBallConstraint.Speed

The constraint's desired speed when
[ActuatorType](SlidingBallConstraint.md) is set to
[Servo](../enums/ActuatorType.md), as the constraint translates towards its
[TargetPosition](SlidingBallConstraint.md). Measured in
studs per second.


The constraint's desired speed when
[ActuatorType](SlidingBallConstraint.md) is set to
[Servo](../enums/ActuatorType.md), as the constraint translates towards its
[TargetPosition](SlidingBallConstraint.md). Measured in
studs per second.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Servo

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SlidingBallConstraint.TargetPosition

The constraint's attempted target position when
[ActuatorType](SlidingBallConstraint.md) is set to
[Servo](../enums/ActuatorType.md). Measured in studs.


The constraint's attempted target position when
[ActuatorType](SlidingBallConstraint.md) is set to
[Servo](../enums/ActuatorType.md) Measured in studs.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Servo

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SlidingBallConstraint.UpperLimit

The upper positional limit along the **X** axis of
[Attachment0](Constraint.md) if
[LimitsEnabled](SlidingBallConstraint.md) is true.


The upper positional limit along the **X** axis of
[Attachment0](Constraint.md) if
[LimitsEnabled](SlidingBallConstraint.md) is true.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SlidingBallConstraint.Velocity

The constraint's attempted velocity when
[ActuatorType](SlidingBallConstraint.md) is set to
[Motor](../enums/ActuatorType.md). Measured in studs per second.


The constraint's attempted velocity when
[ActuatorType](SlidingBallConstraint.md) is set to
[Motor](../enums/ActuatorType.md). Measured in studs per second.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Motor

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#slidingballconstraint) — 12 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
