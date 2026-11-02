---
title: ActuatorRelativeTo — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ActuatorRelativeTo.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ActuatorRelativeTo.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ActuatorRelativeTo

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ActuatorRelativeTo.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines the coordinate frame in which a mover constraint's directional
properties are expressed.


Determines the coordinate frame in which a mover constraint's directional
properties — such as force, velocity, or torque vectors — are interpreted.
Used by the [VectorForce.RelativeTo](../classes/VectorForce.md), [LinearVelocity.RelativeTo](../classes/LinearVelocity.md),
[Torque.RelativeTo](../classes/Torque.md), and [AngularVelocity.RelativeTo](../classes/AngularVelocity.md) properties,
as well as [AlignPosition.ForceRelativeTo](../classes/AlignPosition.md). When set to
[Attachment0](ActuatorRelativeTo.md) or
[Attachment1](ActuatorRelativeTo.md), the direction rotates with the
referenced attachment's orientation; when set to
[World](ActuatorRelativeTo.md), it remains fixed in world space.


## Items

### Attachment0

The directional property is interpreted in the local coordinate frame of
[Attachment0](../classes/Constraint.md), rotating with its parent part.


**Value:** 0

### Attachment1

The directional property is interpreted in the local coordinate frame of
[Attachment1](../classes/Constraint.md), rotating with its parent part.


**Value:** 1

### World

The directional property is interpreted in world-space coordinates,
remaining constant regardless of part orientation.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
