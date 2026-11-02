---
title: BodyPosition — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BodyPosition.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyPosition.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BodyPosition

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyPosition.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Applies a force to maintain a constant position.


The `BodyPosition` object applies a force on an assembly such that it will
maintain a constant position in the world. The
[Position](BodyPosition.md) property, not to be confused with
[BasePart.Position](BasePart.md), controls the target world position. This is the
translational counterpart to a [BodyGyro](BodyGyro.md).

If you need further control on a force applied to an object, consider using a
[BodyForce](BodyForce.md) or [BodyThrust](BodyThrust.md) instead.

The strength of the force applied by this object is controlled by several
factors, namely the distance to the goal position: the force is stronger when
farther away from the goal. This is amplified by [P](BodyPosition.md)
(power). The present velocity will also dampen the force applied by this
object, and this is amplified by [D](BodyPosition.md) (dampening). The
resulting force is then capped by [MaxForce](BodyPosition.md). Note
the force applied on the assembly to achieve the goal position may vary on a
per-axis basis.


**Inherits:** [BodyMover](BodyMover.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** This object is deprecated and should not be used for new work. Use
`Class.AlignPosition` instead, and see the
[legacy conversion notes](../../../physics/mover-constraints.md#legacy-mover-conversion).


**Memory Category:** Instances

## Properties

### BodyPosition.D

Determines the amount of dampening to use in reaching the goal
[Position](BodyPosition.md).


This property determines how much dampening will be applied to the force
used toward reaching the goal [Position](BodyPosition.md). When
the assembly approaches the goal position it needs to decelerate,
otherwise it will move past the goal and have to stop and re-accelerate
back toward the goal. This is often creates an undesirable
"rubber‑banding" effect, avoided by applying dampening. The higher this
value is set, the greater the dampening curve becomes, or the slower the
assembly will approach the goal position.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### BodyPosition.MaxForce

Determines the limit on how much force that may be applied to each axis.


This property determines the limit on the amount of force that may be
applied on each axis in reaching the goal
[Position](BodyPosition.md). If an assembly isn't moving,
consider increasing this value and also check that it is not
[Anchored](BasePart.md) or attached to any anchored assemblies.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### BodyPosition.maxForce

**Type:** Vector3

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This property is a deprecated variant of `Class.BodyPosition.MaxForce`
which should be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics"]

### BodyPosition.P

Determines how aggressive of a force is applied in reaching the goal
position.


This property determines how much power is used while applying force in
order to reach the goal [Position](BodyPosition.md). The higher
this value, the more power will be used and the faster it will be used.
The force the [BodyPosition](BodyPosition.md) exerts increases as the difference
between the assembly's current position and the goal position increases.
This property is multiplied to this force to either amplify or diminish
it.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### BodyPosition.Position

Determines the goal position towards which force will be applied.


This property determines the goal position towards which the
[BodyPosition](BodyPosition.md) will apply force.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### BodyPosition.position

**Type:** Vector3

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This is a deprecated variant of `Class.BodyPosition.Position` which should
be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics"]

## Methods

### BodyPosition:GetLastForce

Returns the last force in the object.


This function returns the last force in the object.


**Returns**

- result (`Vector3`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### BodyPosition:lastForce

Returns the last force in the object.


The lastForce function returns the last force in the object.


**Returns**

- result (`Vector3`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This property has been superseded by `Class.BodyPosition:GetLastForce()`
which should be used in new work instead,


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

## Events

### BodyPosition.ReachedTarget

Fired when the Parent of the BodyPosition reaches the desired
[BodyPosition.Position](BodyPosition.md) (within .1 studs). Once this event fires it
will not fire again until [BodyPosition.Position](BodyPosition.md) is updated.


Fired when the Parent of the BodyPosition reaches the desired
[BodyPosition.Position](BodyPosition.md) (within .1 studs). Once this event fires it
will not fire again until [BodyPosition.Position](BodyPosition.md) is updated.


**Security:** None

**Capabilities:** ["Physics"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#bodyposition) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
