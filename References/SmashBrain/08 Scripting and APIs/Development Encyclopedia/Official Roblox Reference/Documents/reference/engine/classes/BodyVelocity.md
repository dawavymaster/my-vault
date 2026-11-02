---
title: BodyVelocity — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BodyVelocity.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyVelocity.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BodyVelocity

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyVelocity.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Applies a force to maintain a constant velocity.


The `BodyVelocity` object applies a force on an assembly such that it will
maintain a constant velocity. The [Velocity](BodyVelocity.md)
property, not to be confused with [BasePart.AssemblyLinearVelocity](BasePart.md),
controls the goal velocity.

[BodyVelocity](BodyVelocity.md) is the linear counterpart to [BodyAngularVelocity](BodyAngularVelocity.md).
If you need the assembly to move toward a goal position, use
[BodyPosition](BodyPosition.md) instead. If you need further control on a force applied
to an object, consider using a [BodyForce](BodyForce.md) or [BodyThrust](BodyThrust.md)
instead.

The strength of the force applied by this object is controlled by several
factors, namely the difference between the assembly's current velocity and the
goal velocity. This is multiplied by [P](BodyVelocity.md) (power) to
either amplify or diminish it. The resulting force is then capped by
[MaxForce](BodyVelocity.md).


**Inherits:** [BodyMover](BodyMover.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** This object is deprecated and should not be used for new work. Use
`Class.LinearVelocity` instead, and see the
[legacy conversion notes](../../../physics/mover-constraints.md#legacy-mover-conversion).


**Memory Category:** Instances

## Properties

### BodyVelocity.MaxForce

Determines the limit on how much force that may be applied to each axis.


This property determines the limit on the amount of force that may be
applied on each axis in reaching the goal
[Velocity](BodyVelocity.md). If an assembly isn't moving,
consider increasing this value and also check that it is not
[Anchored](BasePart.md) or attached to any anchored assemblies.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### BodyVelocity.maxForce

**Type:** Vector3

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This property is a deprecated variant of `Class.BodyVelocity.MaxForce`
which should be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics"]

### BodyVelocity.P

Determines how aggressive of a force is applied in reaching the goal
velocity.


This property determines how much power is used while applying force in
order to reach the goal [Velocity](BodyVelocity.md). The higher
this value, the more power will be used and the faster it will be used.
The force the [BodyVelocity](BodyVelocity.md) exerts increases as the difference
between the assembly's current velocity and the goal velocity increases.
This property is multiplied to this force to either amplify or diminish
it.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### BodyVelocity.Velocity

Determines the goal velocity.


This property (not to be confused with [BasePart.Velocity](https://create.roblox.com/docs/reference/engine/classes/BasePart.md%29)
determines the target velocity towards which force will be exerted. It is
specified relative to the world, not the assembly.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### BodyVelocity.velocity

**Type:** Vector3

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This property is a deprecated variant of `Class.BodyVelocity.Velocity`
which should be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics"]

## Methods

### BodyVelocity:GetLastForce

Not implemented and will always return the `0` vector.


This method is not implemented and it will always return the `0` vector.
You are advised to use [AlignPosition](AlignPosition.md) instead.


**Returns**

- result (`Vector3`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### BodyVelocity:lastForce

Returns the last force in the object.


Returns the last force in the object.


**Returns**

- result (`Vector3`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#bodyvelocity) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
