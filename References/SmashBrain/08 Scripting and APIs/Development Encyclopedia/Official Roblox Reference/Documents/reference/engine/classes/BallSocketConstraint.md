---
title: BallSocketConstraint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BallSocketConstraint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BallSocketConstraint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BallSocketConstraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BallSocketConstraint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Forces its two attachments into the same position and allows them to freely
rotate about all three axes, with optional limits to restrict both tilt and
twist.


A `BallSocketConstraint` constrains its [Attachments](Attachment.md) so that
they occupy the same position. By default it allows both attachments to freely
rotate about all of their axes, but if
[LimitsEnabled](BallSocketConstraint.md) is `true`, the
attachments can only rotate in a limited cone.

Note that if this constraint attaches one part (**A**) to another part (**B**)
that is anchored or connected to an anchored part (**Z**), part **A** will not
be locally simulated when interacting with a player.

When configuring this constraint, it may be helpful to study
[Roblox Units](../../../physics/units.md) to understand how Roblox units
compare to metric units.

#### Limits

You can set limits to restrict both **tilt** and **twist** of a ball socket,
similar to how a human's head can tilt and turn within a limited axial range.
Enabling the [LimitsEnabled](BallSocketConstraint.md) property
exposes the [UpperAngle](BallSocketConstraint.md) value to
restrict **tilt** within a cone; it also exposes the
[TwistLimitsEnabled](BallSocketConstraint.md) property
which, when enabled, lets you restrict **twist** rotation through the
[TwistLowerAngle](BallSocketConstraint.md) and
[TwistUpperAngle](BallSocketConstraint.md) limits.


**Inherits:** [Constraint](Constraint.md)

**Memory Category:** BaseParts

## Properties

### BallSocketConstraint.LimitsEnabled

Sets whether the `BallSocketConstraint` sets a limit on rotation based on
[UpperAngle](BallSocketConstraint.md).


Sets whether the `BallSocketConstraint` has a limit on rotation based on
[UpperAngle](BallSocketConstraint.md). When `true`, it
enforces that its [Attachment1](Constraint.md) isn't rotated
more than a set angle from its [Attachment0](Constraint.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** BallSocket

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### BallSocketConstraint.MaxFrictionTorque

Sets the maximum frictional torque applied to keep its
[Attachments](Attachment.md) aligned.


Sets the maximum frictional torque applied to keep its
[Attachments](Attachment.md) aligned.

`MaxFrictionTorque` specifies the stiffness of the `BallSocketConstraint`
(how much it resists rotation around its [Attachments](https://create.roblox.com/docs/reference/engine/classes/Attachment.md%29).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Friction

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### BallSocketConstraint.Radius

The visualized radius of the `BallSocketConstraint`.


The visualized radius of the `BallSocketConstraint`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### BallSocketConstraint.Restitution

How elastic [Attachments](Attachment.md) connected by a
`BallSocketConstraint` will be when they reach the end of the range
specified by [UpperAngle](BallSocketConstraint.md) when
[LimitsEnabled](BallSocketConstraint.md) is `true`.


How elastic [Attachments](Attachment.md) connected by a
`BallSocketConstraint` will be when they reach the end of the range
specified by [UpperAngle](BallSocketConstraint.md) when
[LimitsEnabled](BallSocketConstraint.md) is `true`.
Constrained between 0 and 1.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### BallSocketConstraint.TwistLimitsEnabled

Sets whether the `BallSocketConstraint` sets a limit on twist rotation
based on [TwistUpperAngle](BallSocketConstraint.md) and
[TwistLowerAngle](BallSocketConstraint.md).


Sets whether the `BallSocketConstraint` sets a limit on twist rotation
based on [TwistUpperAngle](BallSocketConstraint.md) and
[TwistLowerAngle](BallSocketConstraint.md). The twist
angle is defined as the angle between the **Y** axis of
[Attachment1](Constraint.md) and the **Y** axis of
[Attachment0](Constraint.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### BallSocketConstraint.TwistLowerAngle

Sets the lower twist rotation limit of the `BallSocketConstraint`, as long
as [TwistLimitsEnabled](BallSocketConstraint.md) is
`true`.


Sets the lower twist rotation limit of the `BallSocketConstraint`, as long
as [TwistLimitsEnabled](BallSocketConstraint.md) is
`true`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** TwistLimits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### BallSocketConstraint.TwistUpperAngle

Sets the upper twist rotation limit of the `BallSocketConstraint`, as long
as [TwistLimitsEnabled](BallSocketConstraint.md) is
`true`.


Sets the upper twist rotation limit of the `BallSocketConstraint`, as long
as [TwistLimitsEnabled](BallSocketConstraint.md) is
`true`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** TwistLimits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### BallSocketConstraint.UpperAngle

Sets the upper rotation limit of the `BallSocketConstraint`, as long as
[LimitsEnabled](BallSocketConstraint.md) is `true`.


Sets the upper rotation limit of the `BallSocketConstraint`, as long as
[LimitsEnabled](BallSocketConstraint.md) is `true`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#ballsocketconstraint) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
