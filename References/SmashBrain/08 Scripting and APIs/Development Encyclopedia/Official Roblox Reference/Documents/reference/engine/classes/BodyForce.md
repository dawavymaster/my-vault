---
title: BodyForce — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BodyForce.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyForce.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BodyForce

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyForce.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Applies a constant force to an object.


The `BodyForce` object applies (or exerts) a force on the assembly to which it
is parented. If the magnitude of such a force is great enough, assemblies can
begin to accelerate. The force is determined by the
[Force](BodyForce.md) property, and is defined on the three world
axes.

A `BodyForce` alone cannot apply a torque (it cannot cause the parent to
rotate on its own). To apply a force at a specific point or apply forces
relative to the orientation of the assembly, use a [BodyThrust](BodyThrust.md) instead.


**Inherits:** [BodyMover](BodyMover.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** This object is deprecated and should not be used for new work. Use
`Class.VectorForce` instead, and see the
[legacy conversion notes](../../../physics/mover-constraints.md#legacy-mover-conversion).


**Memory Category:** Instances

## Properties

### BodyForce.Force

Determines the force exerted on each axis.


This property determines the magnitude of force exerted on each axis,
relative to the world.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### BodyForce.force

Determines the amount of force applied on each axis.


A deprecated variant of [BodyForce.Force](BodyForce.md) that indicates the amount
of force applied on each axis.


**Type:** Vector3

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This deprecated property is a variant of `Class.BodyForce.Force` which
should be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Goals

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#bodyforce) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
