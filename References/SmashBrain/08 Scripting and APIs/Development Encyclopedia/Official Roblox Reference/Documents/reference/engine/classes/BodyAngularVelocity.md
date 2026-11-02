---
title: BodyAngularVelocity — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BodyAngularVelocity.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyAngularVelocity.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BodyAngularVelocity

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyAngularVelocity.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Applies a torque to maintain a constant angular velocity.


The `BodyAngularVelocity` object applies a torque (rotational force) on an
assembly such that it maintains a constant angular velocity as determined by
its [AngularVelocity](BodyAngularVelocity.md) property. This
allows for the creation of assemblies that continually rotate. It is the
rotational counterpart to a [BodyVelocity](BodyVelocity.md). If you would like to
maintain a constant angular displacement, use a [BodyGyro](BodyGyro.md) instead.


**Inherits:** [BodyMover](BodyMover.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** This object is deprecated and should not be used for new work. Use
`Class.AngularVelocity` instead, and see the
[legacy conversion notes](../../../physics/mover-constraints.md#legacy-mover-conversion).


**Memory Category:** Instances

## Properties

### BodyAngularVelocity.AngularVelocity

Determines the axis of rotation (direction) and the rotational velocity
(magnitude) in radians/s.


This property is a [Vector3](../datatypes/Vector3.md) which determines the goal angular
velocity a [BodyAngularVelocity](BodyAngularVelocity.md) should maintain through the
exertion of torque. For this property, the direction of the vector is the
axis of rotation. The magnitude is the angular velocity in **radians per
second**.

You can multiply a [Vector3](../datatypes/Vector3.md) by [math.rad(360)](../libraries/math.md), or `2π`,
in order to convert angular frequency (rotations per second) into the
desired angular velocity (radians per second).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### BodyAngularVelocity.angularvelocity

**Type:** Vector3

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This deprecated property is a variant of
`Class.BodyAngularVelocity.AngularVelocity` which should be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics"]

### BodyAngularVelocity.MaxTorque

Determines the limit of torque that may be exerted on each world axis.


This property determines the limit of the torque that may be exerted on
each world axis. If an assembly isn't moving, consider raising this value
and also check that it is not [Anchored](BasePart.md) or
attached to another anchored assembly). See also
[P](BodyAngularVelocity.md) (power).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### BodyAngularVelocity.maxTorque

Determines how much force can be applied to each axis.


The maxTorque property is a deprecated variant of
[BodyAngularVelocity.MaxTorque](BodyAngularVelocity.md) that lets you set how much force
could be applied to each axis.


**Type:** Vector3

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This deprecated property is a variant of
`Class.BodyAngularVelocity.MaxTorque` which should be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics"]

### BodyAngularVelocity.P

Determines how aggressive of a torque is applied in reaching the goal
angular velocity.


This property determines how much power is used while applying torque in
order to reach the goal
[AngularVelocity](BodyAngularVelocity.md). The higher
this value, the more power will be used and the faster it will be used.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#bodyangularvelocity) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
