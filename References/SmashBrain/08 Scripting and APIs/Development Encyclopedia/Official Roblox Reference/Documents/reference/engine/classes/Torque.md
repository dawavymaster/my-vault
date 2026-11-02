---
title: Torque — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Torque.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Torque.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Torque

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Torque.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Applies constant torque to an assembly from its center of mass.


A `Torque` constraint applies constant torque to an assembly from its center
of mass. Alternatively:

- Because the `Torque` constraint applies **constant** torque and angular
  acceleration, very high speeds may result if no other forces are involved.
  If you want to maintain a more steady velocity over time, use an
  [AngularVelocity](AngularVelocity.md) constraint.
- If you only need **initial** velocity, set the
  [AssemblyAngularVelocity](BasePart.md) property
  directly on the assembly.

When configuring this constraint, it may be helpful to study
[Roblox Units](../../../physics/units.md) to understand how Roblox units
compare to metric units.

#### Relativity

By default, torque is applied relative to
[Attachment0](Constraint.md). If the parent assembly rotates,
the torque will change direction to match the adjusted orientation of the
attachment.

If [RelativeTo](Torque.md) is set to
[World](../enums/ActuatorRelativeTo.md), torque will be applied in world coordinates,
independent of the parent or attachment orientations.

If [RelativeTo](Torque.md) is set to
[Attachment1](../enums/ActuatorRelativeTo.md), torque will be applied relative to
[Attachment1](Constraint.md) and, if the attachment rotates,
change to match its orientation.


**Inherits:** [Constraint](Constraint.md)

**Memory Category:** BaseParts

## Properties

### Torque.RelativeTo

The [CFrame](../datatypes/CFrame.md) in which the torque is expressed.


The [CFrame](../datatypes/CFrame.md) in which the torque is expressed.


**Type:** ActuatorRelativeTo

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Torque

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### Torque.Torque

The strength and direction of the torque.


The strength and direction of the torque.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Torque

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
