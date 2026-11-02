---
title: BodyThrust — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BodyThrust.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyThrust.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BodyThrust

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyThrust.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Applies a constant force to an object at a specific point.


The `BodyThrust` object applies a force relative to the assembly to which it
is parented at a specific location. It behaves similar to a [BodyForce](BodyForce.md)
except that this object's force applies at a specific point
([Location](https://create.roblox.com/docs/reference/engine/classes/BodyThrust.md%29), allowing you to exert a torque
(rotational force). To apply a force dynamically so that an assembly maintains
a constant angular velocity, use a [BodyAngularVelocity](BodyAngularVelocity.md) instead. To
apply a force dynamically so that an assembly maintains a constant orientation
(angular position), use a [BodyGyro](BodyGyro.md).


**Inherits:** [BodyMover](BodyMover.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** This object is deprecated and should not be used for new work. Use
`Class.VectorForce` instead, and see the
[legacy conversion notes](../../../physics/mover-constraints.md#legacy-mover-conversion).


**Memory Category:** Instances

## Properties

### BodyThrust.Force

Determines the amount of force exerted on each axis relative to the
assembly.


This property determines the amount of force exerted on each axis relative
to the assembly. The force is exerted at the
[Location](BodyThrust.md) which is also relative to the
assembly.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### BodyThrust.force

**Type:** Vector3

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This property is a deprecated variant of `Class.BodyThrust.Force|Force`
which should be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics"]

### BodyThrust.Location

Determines the relative position where the [Force](BodyThrust.md)
is exerted.


This property determines the relative position where the
[Force](BodyThrust.md) is exerted. This is the primary means for
turning force into torque.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### BodyThrust.location

**Type:** Vector3

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This property is a deprecated variant of `Class.BodyThrust.Location` which
should be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#bodythrust) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
