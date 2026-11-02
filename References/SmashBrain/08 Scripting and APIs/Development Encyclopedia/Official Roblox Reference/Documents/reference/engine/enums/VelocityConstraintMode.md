---
title: VelocityConstraintMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/VelocityConstraintMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VelocityConstraintMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VelocityConstraintMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VelocityConstraintMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The velocity constraint mode property controls how the linear velocity of the
attachment(s) is constrained.


The velocity constraint mode sets how the attachment velocity is constrained.
The velocity can be constrained to a line, a plane or a vector. See each mode
for more details.


## Items

### Line

The velocity component in the direction of the line is constrained to the
specified value. The line direction is based on the
[RelativeTo](../classes/LinearVelocity.md) property:

- [Attachment0](ActuatorRelativeTo.md) - The line direction is the
  primary axis of [Attachment0](../classes/Constraint.md).
- [Attachment1](ActuatorRelativeTo.md) - The line direction is the
  primary axis of [Attachment1](../classes/Constraint.md).
- [World](ActuatorRelativeTo.md) - The line direction must be specified.


**Value:** 0

### Plane

The velocity components in the plane are constrained to the specified
values. The plane tangents are based on the
[RelativeTo](../classes/LinearVelocity.md) property:

- [Attachment0](ActuatorRelativeTo.md) - The plane tangents are the two
  axes of [Attachment0](../classes/Constraint.md).
- [Attachment1](ActuatorRelativeTo.md) - The plane tangents are the two
  axes of [Attachment1](../classes/Constraint.md).
- [World](ActuatorRelativeTo.md) - The two plane tangents must be
  specified


**Value:** 1

### Vector

The velocity components must be equal to the vector components specified.
The coordinate system of the vector is based on the
[RelativeTo](../classes/LinearVelocity.md) property:

- [Attachment0](ActuatorRelativeTo.md) - The vector components are in the
  coordinate system defined by the axes of
  [Attachment0](../classes/Constraint.md).
- [Attachment1](ActuatorRelativeTo.md) - The vector components are in the
  coordinate system defined by the axes of
  [Attachment1](../classes/Constraint.md).
- [World](ActuatorRelativeTo.md) - The coordinate system is in the world
  and the vector components must be specified.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
