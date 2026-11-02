---
title: AlignOrientation — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AlignOrientation.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AlignOrientation.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AlignOrientation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AlignOrientation.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Constraint which applies torque to align two attachments, or to align one
attachment with a goal orientation.


The `AlignOrientation` constraint applies torque to align two attachments, or
to align one attachment with a goal orientation. As indicated by the name, it
only affects the **orientation** of the attachments, not their position (to
align attachments **positionally**, see [AlignPosition](https://create.roblox.com/docs/reference/engine/classes/AlignPosition.md%29).

Torque created by `AlignOrientation` is applied about the center of mass of
the parent of the attachments, or the center of mass of parts rigidly
connected to the parents.

When configuring this constraint, it may be helpful to study
[Roblox Units](../../../physics/units.md) to understand how Roblox units
compare to metric units.

#### Affected Axes

The axes affected by torque are controlled through the constraint's
[AlignType](AlignOrientation.md) property. When set to
[PrimaryAxisParallel](../enums/AlignType.md),
[PrimaryAxisPerpendicular](../enums/AlignType.md) or
[PrimaryAxisLookAt](../enums/AlignType.md), torque will only occur when the primary
axes become misaligned. Otherwise, the constraint will apply torque about all
3 axes to achieve alignment.

#### Reactionary Torque

By default, the constraint only applies torque to
[Attachment0](Constraint.md) while
[Attachment1](Constraint.md) remains unaffected. If desired,
torque can be applied to both attachments in **equal and opposite directions**
by enabling
[ReactionTorqueEnabled](AlignOrientation.md).

#### Torque Magnitude

You can configure this constraint to apply the maximum torque that constraints
allow through the [RigidityEnabled](AlignOrientation.md)
property. When `true`, the physics solver reacts as quickly as possible to
complete the alignment. When `false`, the torque is determined by
[MaxTorque](AlignOrientation.md),
[MaxAngularVelocity](AlignOrientation.md), and
[Responsiveness](AlignOrientation.md).

#### Attachment Mode

This constraint can use either **one** or **two** attachments in calculating
its goal. See [Mode](AlignOrientation.md) for details.


**Inherits:** [Constraint](Constraint.md)

**Memory Category:** BaseParts

## Properties

### AlignOrientation.AlignType

The constraint's axis alignment type.


Specifies the desired relationship between the primary axes of
[Attachment0](Constraint.md) and the goal. Available options
are [AllAxes](../enums/AlignType.md), [PrimaryAxisParallel](../enums/AlignType.md),
[PrimaryAxisPerpendicular](../enums/AlignType.md), and
[PrimaryAxisLookAt](../enums/AlignType.md). The constraint will attempt to
maintain the specified relationship, as given by the [AlignType](../enums/AlignType.md), by
applying torques onto the relevant axes.


**Type:** AlignType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AlignOrientation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### AlignOrientation.CFrame

The [CFrame](../datatypes/CFrame.md) orientation with which the constraint will attempt
to match the orientation of [Attachment0](Constraint.md).


The [CFrame](../datatypes/CFrame.md) orientation (translation component ignored) with
which the constraint will attempt to match the orientation of
[Attachment0](Constraint.md). Only used when
[Mode](AlignOrientation.md) is set to
[OneAttachment](../enums/OrientationAlignmentMode.md).


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** TargetOrientation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### AlignOrientation.LookAtPosition

A [Vector3](../datatypes/Vector3.md) world space location toward which the primary axis
will attempt to align.


A [Vector3](../datatypes/Vector3.md) world space location toward which the primary axis
will attempt to align. This is only active when
[AlignType](AlignOrientation.md) is set to
[PrimaryAxisLookAt](../enums/AlignType.md) and [Mode](AlignOrientation.md)
is set to [OneAttachment](../enums/OrientationAlignmentMode.md).


**Type:** Vector3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** TargetOrientation

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### AlignOrientation.MaxAngularVelocity

Maximum angular velocity the constraint can use to reach its goal.


Maximum angular velocity the constraint can use to reach its goal. Only
used if [RigidityEnabled](AlignOrientation.md) is
`false`.

Note that [MaxAngularVelocity](AlignOrientation.md),
as well as [MaxTorque](AlignOrientation.md), are **caps** to
the angular velocity and torque respectively. The actual scale is
determined by [Responsiveness](AlignOrientation.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Compliance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### AlignOrientation.MaxTorque

Maximum torque the constraint can use to reach its goal.


Maximum torque the constraint can use to reach its goal. Only used if
[RigidityEnabled](AlignOrientation.md) is `false`.

Note that [MaxTorque](AlignOrientation.md), as well as
[MaxAngularVelocity](AlignOrientation.md), are
**caps** to the torque and angular velocity respectively. The actual scale
is determined by [Responsiveness](AlignOrientation.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Compliance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### AlignOrientation.Mode

Whether the constraint uses one or two attachments in calculating its
goal.


Whether the constraint uses **one** or **two** attachments in calculating
its goal. By default, this is
[TwoAttachment](../enums/OrientationAlignmentMode.md), meaning that the constraint
attempts to match the orientation of
[Attachment0](Constraint.md) with the orientation of
[Attachment1](Constraint.md), disregarding
[CFrame](AlignOrientation.md),
[PrimaryAxis](AlignOrientation.md), and
[SecondaryAxis](AlignOrientation.md).

If set to [OneAttachment](../enums/OrientationAlignmentMode.md), the constraint
disregards [Attachment1](Constraint.md) and attempts to
match the orientation of [Attachment0](Constraint.md) with
the orientation of [CFrame](AlignOrientation.md), or match the
attachment's [Axis](Attachment.md) and
[SecondaryAxis](Attachment.md) with the constraint's
[PrimaryAxis](AlignOrientation.md) and
[SecondaryAxis](AlignOrientation.md) properties
respectively.


**Type:** OrientationAlignmentMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AlignmentMode

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### AlignOrientation.PrimaryAxis

The direction of the goal's **X** axis, represented as a unit
[Vector3](../datatypes/Vector3.md).


The direction of the goal's **X** axis, represented as a unit
[Vector3](../datatypes/Vector3.md). Only used when [Mode](AlignOrientation.md) is
[OneAttachment](../enums/OrientationAlignmentMode.md).


**Type:** Vector3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** TargetOrientation

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### AlignOrientation.PrimaryAxisOnly

Determines how the constraint's axes are affected by torque.


Determines how the constraint's axes are affected by torque. If `false`
(default), the constraint will apply torque about all 3&nbsp;axes to
achieve alignment. If `true`, torque will only occur when the primary axes
become misaligned.

Enabling [PrimaryAxisOnly](AlignOrientation.md) also
enables the [AlignType](AlignOrientation.md) property.


**Type:** boolean

**Deprecation Message:** This property is deprecated. Depending on your usage case, set
`Class.AlignOrientation.AlignType|AlignType` directly to
`Enum.AlignType|PrimaryAxisParallel`,
`Enum.AlignType|PrimaryAxisPerpendicular` or
`Enum.AlignType|PrimaryAxisLookAt` instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AlignOrientation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### AlignOrientation.ReactionTorqueEnabled

Whether the constraint applies torque only to
[Attachment0](Constraint.md), or to both attachments in
equal and opposite directions.


If `false` (default), the constraint only applies torque to
[Attachment0](Constraint.md) while
[Attachment1](Constraint.md) remains unaffected. If `true`,
the constraint applies torque to both attachments in **equal and opposite
directions**.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AlignOrientation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### AlignOrientation.Responsiveness

Controls how quickly the constraint reaches its goal. Higher values cause
the attachment(s) to align more rapidly.


Controls how quickly the constraint reaches its goal. Higher values cause
the attachment(s) to align more rapidly. Value can be between 5 and 200.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Compliance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### AlignOrientation.RigidityEnabled

Whether torque is dependent on other properties, or if the physics solver
reacts as quickly as possible to complete the alignment.


Whether torque is dependent on other properties, or if the physics solver
reacts as quickly as possible to complete the alignment. If `false`
(default), the torque is determined by
[MaxTorque](AlignOrientation.md),
[MaxAngularVelocity](AlignOrientation.md), and
[Responsiveness](AlignOrientation.md). If `true`, the
physics solver reacts as quickly as possible to complete the alignment.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AlignOrientation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### AlignOrientation.SecondaryAxis

The direction of the goal's **Y** axis, represented as a unit
[Vector3](../datatypes/Vector3.md).


The direction of the goal's **Y** axis, represented as a unit
[Vector3](../datatypes/Vector3.md). Only used when [Mode](AlignOrientation.md) is
[OneAttachment](../enums/OrientationAlignmentMode.md).


**Type:** Vector3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** TargetOrientation

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#alignorientation) — 12 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
