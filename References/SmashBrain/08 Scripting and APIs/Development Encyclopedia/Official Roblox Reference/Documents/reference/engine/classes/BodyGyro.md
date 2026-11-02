---
title: BodyGyro — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BodyGyro.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyGyro.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BodyGyro

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyGyro.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Applies a torque to maintain a constant orientation.


The `BodyGyro` object applies a torque (rotational force) on an assembly such
that it maintains a constant angular displacement, or orientation. This allows
for the creation of assemblies that point in a certain direction, as if a real
gyroscope were acting upon it. Essentially, it's the rotational counterpart to
a [BodyPosition](BodyPosition.md).

If you would like to maintain a constant angular velocity, use a
[BodyAngularVelocity](BodyAngularVelocity.md) instead.

The [CFrame](BodyGyro.md) property controls the goal orientation.
Only the angular components of the [CFrame](../datatypes/CFrame.md) are used; position will
make no difference. [MaxTorque](BodyGyro.md) limits the amount of
angular force that may be applied, [P](BodyGyro.md) controls the power
used in achieving the goal orientation, and [D](BodyGyro.md) controls
dampening behavior.


**Inherits:** [BodyMover](BodyMover.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** This object is deprecated and should not be used for new work. Use
`Class.AlignOrientation` instead, and see the
[legacy conversion notes](../../../physics/mover-constraints.md#legacy-mover-conversion).


**Memory Category:** Instances

## Properties

### BodyGyro.CFrame

Determines the target orientation (translational component ignored).


This property (not to be confused with [BasePart.CFrame](https://create.roblox.com/docs/reference/engine/classes/BasePart.md%29) determines
the target orientation towards which torque will be exerted. Since
[BodyGyro](BodyGyro.md) does not apply translational force, the
translational/positional component of the [CFrame](../datatypes/CFrame.md) is ignored.
Consider using one of the following CFrame constructors in setting this
property: [CFrame.fromAxisAngle()](../datatypes/CFrame.md),
[CFrame.fromEulerAnglesXYZ()](../datatypes/CFrame.md), or
[CFrame.fromEulerAnglesYXZ()](../datatypes/CFrame.md).


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### BodyGyro.cframe

**Type:** CFrame

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This property is a deprecated variant of `Class.BodyGyro.CFrame` which
should be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics"]

### BodyGyro.D

Determines the amount of dampening to use in reaching the goal
[CFrame](BodyGyro.md).


This property defines how much dampening will be applied to the torque
used to reach the goal [CFrame](BodyGyro.md). When the assembly
approaches the goal orientation, it needs to decelerate, otherwise it will
rotate past the goal and have to stop and re-accelerate back toward the
goal. This often creates an undesirable "rubber‑banding" effect, avoided
by applying dampening. The higher this value is set, the greater the
dampening curve becomes, or the slower the assembly will approach the goal
orientation.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### BodyGyro.MaxTorque

Determines the limit on how much torque that may be applied to each axis.


This property determines the limit on the amount of torque that may be
applied on each axis in reaching the goal orientation
([CFrame](https://create.roblox.com/docs/reference/engine/classes/BodyGyro.md%29). If an assembly isn't moving, consider
increasing this value and also check that it is not
[Anchored](BasePart.md) or attached to any anchored assemblies.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### BodyGyro.maxTorque

**Type:** Vector3

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This property is a deprecated variant of `Class.BodyGyro.MaxTorque` which
should be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics"]

### BodyGyro.P

Determines how aggressive of a torque is applied in reaching the goal
orientation.


This property determines how much power is used while applying torque in
order to reach the goal [CFrame](BodyGyro.md). The higher this
value, the more power will be used and the faster it will be used.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#bodygyro) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
