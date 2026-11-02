---
title: LinearVelocity — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/LinearVelocity.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LinearVelocity.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# LinearVelocity

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LinearVelocity.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Applies force on an assembly to maintain a constant linear velocity.


The `LinearVelocity` constraint applies force on an assembly to maintain a
**constant** linear velocity. It can be set to apply force along a
[Vector3](../datatypes/Vector3.md), line, or 2D&nbsp;plane. Alternatively:

- If you want to control the amount of force applied, use a
  [VectorForce](VectorForce.md) constraint.
- If you only need **initial** linear velocity, set the
  [AssemblyLinearVelocity](BasePart.md) property
  directly on the assembly.

When configuring this constraint, it may be helpful to study
[Roblox Units](../../../physics/units.md) to understand how Roblox units
compare to metric units.

#### Relativity

Application of velocity can be controlled through the constraint's
[RelativeTo](LinearVelocity.md) property. If set to
[World](../enums/ActuatorRelativeTo.md), force will be applied in world coordinates,
independent of the parent or attachment orientations. If set to
[Attachment0](../enums/ActuatorRelativeTo.md) or
[Attachment1](../enums/ActuatorRelativeTo.md), force will be applied relative to
[Attachment0](Constraint.md) or
[Attachment1](Constraint.md) respectively.


**Inherits:** [Constraint](Constraint.md)

**Memory Category:** BaseParts

## Properties

### LinearVelocity.ForceLimitMode

Determines how the constraint force will be limited.


Determines how the constraint force will be limited. When set to
[Magnitude](../enums/ForceLimitMode.md), the constraint force will have a
magnitude less than [MaxForce](LinearVelocity.md). When set to
[PerAxis](../enums/ForceLimitMode.md), the force along each axis will be less than
the corresponding value in
[MaxAxesForce](LinearVelocity.md) when
[VelocityConstraintMode](LinearVelocity.md) is
[Vector](../enums/VelocityConstraintMode.md) or the corresponding value in
[MaxPlanarAxesForce](LinearVelocity.md) when
[VelocityConstraintMode](LinearVelocity.md) is
[Plane](../enums/VelocityConstraintMode.md). Only used when
[ForceLimitsEnabled](LinearVelocity.md) is `true`.


**Type:** ForceLimitMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### LinearVelocity.ForceLimitsEnabled

Determines if the constraint force will be limited or if the physics
solver can apply an unlimited force to achieve the target velocity.


Determines if the constraint force will be limited or if the physics
solver can apply an unlimited force to achieve the target velocity. When
enabled, the constraint force is limited based on
[ForceLimitMode](LinearVelocity.md). When disabled, the
physics solver will always apply a force that is large enough to achieve
the target velocity.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mode

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### LinearVelocity.LineDirection

The normalized [Vector3](../datatypes/Vector3.md) direction for constraining the velocity
along a line.


The normalized [Vector3](../datatypes/Vector3.md) direction for constraining the velocity
along a line, when
[VelocityConstraintMode](LinearVelocity.md) is
set to [Line](../enums/VelocityConstraintMode.md).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Line

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### LinearVelocity.LineVelocity

Float value of the velocity when
[VelocityConstraintMode](LinearVelocity.md) is
set to [Line](../enums/VelocityConstraintMode.md).


Float value of the velocity when
[VelocityConstraintMode](LinearVelocity.md) is
set to [Line](../enums/VelocityConstraintMode.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Line

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### LinearVelocity.MaxAxesForce

Maximum force along each axis that the constraint can apply to achieve the
vector velocity. Only used if
[ForceLimitsEnabled](LinearVelocity.md) is `true`,
[ForceLimitMode](LinearVelocity.md) is
[PerAxis](../enums/ForceLimitMode.md), and
[VelocityConstraintMode](LinearVelocity.md) is
[Vector](../enums/VelocityConstraintMode.md).


Maximum force along each axis that the constraint can apply to achieve the
target velocity. Only used if
[ForceLimitsEnabled](LinearVelocity.md) is `true`,
[ForceLimitMode](LinearVelocity.md) is
[PerAxis](../enums/ForceLimitMode.md), and
[VelocityConstraintMode](LinearVelocity.md) is
[Vector](../enums/VelocityConstraintMode.md). The axes used to apply the limit
correspond to the [RelativeTo](LinearVelocity.md) property.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### LinearVelocity.MaxForce

Maximum magnitude of the force vector the constraint can apply.


Maximum magnitude of the force vector the constraint can apply. Only used
if [ForceLimitsEnabled](LinearVelocity.md) is `true`
and [ForceLimitMode](LinearVelocity.md) is
[Magnitude](../enums/ForceLimitMode.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### LinearVelocity.MaxPlanarAxesForce

Maximum force along each axis that the constraint can apply to achieve the
plane velocity. Only used if
[ForceLimitsEnabled](LinearVelocity.md) is `true`,
[ForceLimitMode](LinearVelocity.md) is
[PerAxis](../enums/ForceLimitMode.md), and
[VelocityConstraintMode](LinearVelocity.md) is
[Plane](../enums/VelocityConstraintMode.md).


Maximum force along each axis that the constraint can apply to achieve the
plane velocity. Only used if
[ForceLimitsEnabled](LinearVelocity.md) is `true`,
[ForceLimitMode](LinearVelocity.md) is
[PerAxis](../enums/ForceLimitMode.md), and
[VelocityConstraintMode](LinearVelocity.md) is
[Plane](../enums/VelocityConstraintMode.md). The axes used to apply the limit
correspond to the [RelativeTo](LinearVelocity.md) property.


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### LinearVelocity.PlaneVelocity

[Vector2](../datatypes/Vector2.md) value of the velocity in each tangent direction of the
plane.


[Vector2](../datatypes/Vector2.md) value of the velocity in each tangent direction of the
plane, when
[VelocityConstraintMode](LinearVelocity.md) is
set to [Plane](../enums/VelocityConstraintMode.md).


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Plane

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### LinearVelocity.PrimaryTangentAxis

The primary axis in the plane, when
[VelocityConstraintMode](LinearVelocity.md) is
set to [Plane](../enums/VelocityConstraintMode.md).


The primary axis in the plane, when
[VelocityConstraintMode](LinearVelocity.md) is
set to [Plane](../enums/VelocityConstraintMode.md). Value depends on the value of
[RelativeTo](LinearVelocity.md) as follows:

- If [RelativeTo](LinearVelocity.md) is set to
  [Attachment0](../enums/ActuatorRelativeTo.md), this axis is the
  [Axis](Attachment.md) of
  [Attachment0](Constraint.md).
- If [RelativeTo](LinearVelocity.md) is set to
  [Attachment1](../enums/ActuatorRelativeTo.md), this axis is the
  [Axis](Attachment.md) of
  [Attachment1](Constraint.md).
- If [RelativeTo](LinearVelocity.md) is set to
  [World](../enums/ActuatorRelativeTo.md), this value must be specified in the
  world space.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Plane

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### LinearVelocity.ReactionForceEnabled

Determines whether an equal and opposite reaction force is also applied to
the assembly of [Attachment1](Constraint.md) when
[RelativeTo](LinearVelocity.md) is
[Attachment1](../enums/ActuatorRelativeTo.md).


Determines whether the constraint applies an equal and opposite reaction
force to the assembly of [Attachment1](Constraint.md).
Defaults to `true`. This reaction force is relevant when
[RelativeTo](LinearVelocity.md) is
[ActuatorRelativeTo.Attachment1](../enums/ActuatorRelativeTo.md) — the mode in which the constraint
drives the `Attachment0` assembly's velocity relative to the `Attachment1`
assembly. Because `RelativeTo` defaults to
[ActuatorRelativeTo.World](../enums/ActuatorRelativeTo.md), this property is typically only
meaningful once `RelativeTo` is set to `Attachment1`.

When enabled in that mode, the constraint applies the reaction force to
the `Attachment1` assembly, coupling the two assemblies. When disabled,
the constraint applies force only to the `Attachment0` assembly; the
`Attachment1` assembly receives no reaction force, though its pose and
velocity are still read as the reference frame for the target velocity.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mode

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### LinearVelocity.RelativeTo

Sets the [ActuatorRelativeTo](../enums/ActuatorRelativeTo.md) property for the constraint.


Sets the [ActuatorRelativeTo](../enums/ActuatorRelativeTo.md) property for the constraint.


**Type:** ActuatorRelativeTo

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mode

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### LinearVelocity.SecondaryTangentAxis

The secondary axis in the plane, when
[VelocityConstraintMode](LinearVelocity.md) is
set to [Plane](../enums/VelocityConstraintMode.md).


The secondary axis in the plane, when
[VelocityConstraintMode](LinearVelocity.md) is
set to [Plane](../enums/VelocityConstraintMode.md). Value depends on the value of
[RelativeTo](LinearVelocity.md) as follows:

- If [RelativeTo](LinearVelocity.md) is set to
  [Attachment0](../enums/ActuatorRelativeTo.md), this axis is the
  [SecondaryAxis](Attachment.md) of
  [Attachment0](Constraint.md).
- If [RelativeTo](LinearVelocity.md) is set to
  [Attachment1](../enums/ActuatorRelativeTo.md), this axis is the
  [SecondaryAxis](Attachment.md) of
  [Attachment1](Constraint.md).
- If [RelativeTo](LinearVelocity.md) is set to
  [World](../enums/ActuatorRelativeTo.md), this value must be specified in the
  world space.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Plane

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### LinearVelocity.VectorVelocity

[Vector3](../datatypes/Vector3.md) velocity value when
[VelocityConstraintMode](LinearVelocity.md) is
set to [Vector](../enums/VelocityConstraintMode.md).


[Vector3](../datatypes/Vector3.md) velocity value when
[VelocityConstraintMode](LinearVelocity.md) is
set to [Vector](../enums/VelocityConstraintMode.md).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Vector

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### LinearVelocity.VelocityConstraintMode

The mode of the constraint.


The mode of the constraint: [Line](../enums/VelocityConstraintMode.md),
[Plane](../enums/VelocityConstraintMode.md), or
[Vector](../enums/VelocityConstraintMode.md). Default is
[Vector](../enums/VelocityConstraintMode.md).


**Type:** VelocityConstraintMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mode

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#linearvelocity) — 11 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
