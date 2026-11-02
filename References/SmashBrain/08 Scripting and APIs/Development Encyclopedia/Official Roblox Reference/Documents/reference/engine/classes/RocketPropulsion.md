---
title: RocketPropulsion — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/RocketPropulsion.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RocketPropulsion.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RocketPropulsion

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RocketPropulsion.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Applies a force so that an assembly follows and faces a target part.


The `RocketPropulsion` object applies force on an assembly so that it both
**follows** and **faces** a target. It acts like a hybrid of
[BodyPosition](BodyPosition.md) and [BodyGyro](BodyGyro.md). Unlike other
[BodyMovers](BodyMover.md), `RocketPropulsion` must be instructed to begin
applying or stopping force via [Fire()](RocketPropulsion.md) or
[Abort()](RocketPropulsion.md) respectively.

You can detect when the assembly reaches its target using the
[ReachedTarget](RocketPropulsion.md) event which fires once
the assembly is within the [TargetRadius](RocketPropulsion.md)
of the [Target](RocketPropulsion.md) part.


**Inherits:** [BodyMover](BodyMover.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** This object is deprecated and should not be used for new work. Use
`Class.LineForce` instead, and see the
[legacy conversion notes](../../../physics/mover-constraints.md#legacy-mover-conversion).


**Memory Category:** Instances

## Properties

### RocketPropulsion.CartoonFactor

Determines the tendency of the assembly to face the
[Target](RocketPropulsion.md).


This property determines the tendency of the assembly to face the
[Target](RocketPropulsion.md). By default, this property is set
to `0.7`. If set to `0`, the assembly will make no effort to face the
target.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### RocketPropulsion.MaxSpeed

Determines the maximum speed at which the assembly will move toward the
[Target](RocketPropulsion.md).


This property determines the upper limit of the velocity at which the
assembly will move toward the [Target](RocketPropulsion.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Thrust

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### RocketPropulsion.MaxThrust

Determines the maximum amount of thrust that will be exerted to move the
assembly.


This property determines the upper limit of the thrust that may be exerted
to move the assembly. Assemblies that have high mass will require more
thrust in order to remain airborne and thus track the
[Target](RocketPropulsion.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Thrust

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### RocketPropulsion.MaxTorque

Determines the maximum amount of torque that may be exerted to rotate the
assembly towards the [Target](RocketPropulsion.md).


This property determines the upper limit on the amount of torque that may
be exerted in order to rotate the assembly towards the
[Target](RocketPropulsion.md). It functions similarly to
[BodyGyro.MaxTorque](BodyGyro.md).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Turn

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### RocketPropulsion.Target

Determines the object towards which the assembly should follow/face.


This property determines the object towards which the `RocketPropulsion`
will exert force/torque. If set to `nil`, the
[TargetOffset](RocketPropulsion.md) will be used instead.


**Type:** BasePart

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### RocketPropulsion.TargetOffset

Determines the world offset from the
[Target](RocketPropulsion.md) toward which the force/torque is
exerted.


This property determines the world offset from the
[Target](RocketPropulsion.md). It is especially useful when
[Target](RocketPropulsion.md) is set to `nil`, since this
property then acts as the target position.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### RocketPropulsion.TargetRadius

Determines the maximum distance from the
[Target](RocketPropulsion.md) at which the assembly must be in
order for [ReachedTarget](RocketPropulsion.md) to be
fired.


This property determines the maximum distance from the
[Target](RocketPropulsion.md) at which the assembly must be in
order for [ReachedTarget](RocketPropulsion.md) to be
fired. It does not affect the exerted forces in any way.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### RocketPropulsion.ThrustD

Determines the dampening applied to the assembly in order to prevent it
from overshooting the [Target](RocketPropulsion.md).


This property is used to dampen the velocity of the assembly in order to
prevent it from overshooting the [Target](RocketPropulsion.md)
and causing a "rubber‑banding" effect. It behaves similarly to
[BodyPosition.D](BodyPosition.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Thrust

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### RocketPropulsion.ThrustP

Determines how aggressive of a force is applied in reaching the
[Target](RocketPropulsion.md).


This property determines how much power is used while applying force in
order to reach the [Target](RocketPropulsion.md) position. The
higher this value, the more power will be used and the faster it will be
used. This property works similarly to [BodyPosition.P](BodyPosition.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Thrust

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### RocketPropulsion.TurnD

Determines the amount of dampening that to use in reaching the
[Target](RocketPropulsion.md).


This property specifies how much dampening will be applied to the torque
used to face the [Target](RocketPropulsion.md). When the assembly
approaches the goal orientation, it needs to decelerate, otherwise it will
rotate past the goal and have to stop and re-accelerate back toward the
goal. This often creates an undesirable "rubber‑banding" effect, avoided
by applying dampening. The higher this value is set, the greater the
dampening curve becomes, or the slower the part will approach the goal
orientation.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Turn

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### RocketPropulsion.TurnP

Determines how aggressive of a torque is applied in facing the
[Target](RocketPropulsion.md).


This property determines how much power is used while applying torque in
order to face the [Target](RocketPropulsion.md). The higher this
value, the more power will be used and the faster it will be used.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Turn

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

## Methods

### RocketPropulsion:Abort

Causes the assembly to stop moving toward its
[Target](RocketPropulsion.md).


Causes the assembly to stop moving toward its
[Target](RocketPropulsion.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### RocketPropulsion:Fire

Causes the assembly to start moving toward its
[Target](RocketPropulsion.md).


Causes the assembly to start moving toward its
[Target](RocketPropulsion.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### RocketPropulsion:fire

**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This function is a deprecated variant of `Class.RocketPropulsion:Fire()`
which should be used instead.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

## Events

### RocketPropulsion.ReachedTarget

Fires when the assembly comes within
[TargetRadius](RocketPropulsion.md) of the
[Target](RocketPropulsion.md).


Fires when the assembly comes within
[TargetRadius](RocketPropulsion.md) of the
[Target](RocketPropulsion.md).


**Security:** None

**Capabilities:** ["Physics"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#rocketpropulsion) — 11 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
