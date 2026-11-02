---
title: AngularVelocity — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AngularVelocity.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AngularVelocity.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AngularVelocity

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AngularVelocity.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Applies torque on an assembly to maintain a constant angular velocity.


The `AngularVelocity` constraint applies torque on an assembly to maintain a
**constant** angular velocity. Alternatively:

- If you want to control the amount of torque applied, use a [Torque](Torque.md)
  constraint.
- If you only need **initial** angular velocity, set the
  [AssemblyAngularVelocity](BasePart.md) method
  directly on the assembly.

When configuring this constraint, it may be helpful to study
[Roblox Units](../../../physics/units.md) to understand how Roblox units
compare to metric units.

#### Relativity

Application of velocity can be controlled through the constraint's
[RelativeTo](AngularVelocity.md) property. If set to
[World](../enums/ActuatorRelativeTo.md), the angular velocity vector is used as is. If
set to [Attachment1](../enums/ActuatorRelativeTo.md) and the constraint's
[Attachment1](Constraint.md) property is set to another
attachment, the angular velocity will be affected by that of the other
attachment. Setting [RelativeTo](AngularVelocity.md) to
[Attachment1](../enums/ActuatorRelativeTo.md) also exposes the
[ReactionTorqueEnabled](AngularVelocity.md) property.


**Inherits:** [Constraint](Constraint.md)

**Memory Category:** BaseParts

## Properties

### AngularVelocity.AngularVelocity

A [Vector3](../datatypes/Vector3.md) that gives the desired or target angular velocity.


A [Vector3](../datatypes/Vector3.md) that gives the desired or target angular velocity.
This vector is set in the [CFrame](../datatypes/CFrame.md) expressed by the
[RelativeTo](AngularVelocity.md) property.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Torque

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### AngularVelocity.MaxTorque

Magnitude of the maximum torque the constraint can apply.


Magnitude of the maximum torque the constraint can apply.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Torque

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### AngularVelocity.ReactionTorqueEnabled

Causes the constraint to apply equal and opposite reaction forces.


This property, when enabled, causes the constraint to apply equal and
opposite reaction forces. This is important if the two attached parts can
collide, since without reaction forces collisions can create energy that
would otherwise be disregarded.

When enabled, the reaction forces cause the constraint to act like an
angular motor between the two attachments.

Only meaningful when [RelativeTo](AngularVelocity.md) is set
to [Attachment1](../enums/ActuatorRelativeTo.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Torque

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### AngularVelocity.RelativeTo

The [ActuatorRelativeTo](../enums/ActuatorRelativeTo.md) value specifying the coordinate frame in
which the [AngularVelocity](AngularVelocity.md) vector
is expressed; defaults to [World](../enums/ActuatorRelativeTo.md).


The coordinate frame in which the
[AngularVelocity](AngularVelocity.md) vector is
expressed, selected by an [ActuatorRelativeTo](../enums/ActuatorRelativeTo.md) value. If set to
[World](../enums/ActuatorRelativeTo.md), the angular velocity vector is used as
is. If set to [Attachment1](../enums/ActuatorRelativeTo.md), the angular velocity
is transformed by the [CFrame](../datatypes/CFrame.md) of the assigned attachment.

[RelativeTo](AngularVelocity.md) can also be set to
[Attachment0](../enums/ActuatorRelativeTo.md), but it makes no physical sense and
will lead to unpredictable behaviors.


**Type:** ActuatorRelativeTo

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Torque

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#angularvelocity) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
