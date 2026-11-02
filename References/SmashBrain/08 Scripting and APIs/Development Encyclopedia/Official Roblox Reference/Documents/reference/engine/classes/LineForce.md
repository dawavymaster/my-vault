---
title: LineForce — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/LineForce.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LineForce.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# LineForce

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LineForce.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Applies a force along the theoretical line connecting its two
[Attachments](Attachment.md).


The `LineForce` constraint applies a force along the theoretical line
connecting its two [Attachments](Attachment.md). As the end points
(attachments) move, the direction of force will change accordingly.

When configuring this constraint, it may be helpful to study
[Roblox Units](../../../physics/units.md) to understand how Roblox units
compare to metric units.

#### Force Location

By default, force is applied to either parent at its attachment location. If
desired, force can be focused at each parent's center of mass by enabling
[ApplyAtCenterOfMass](LineForce.md).

#### Inverse Square Law

When [InverseSquareLaw](LineForce.md) is `true`, the force
magnitude is multiplied by the inverse square of the distance, meaning the
force will increase exponentially as the two attachments get closer together,
like magnets. When using this setting, it's recommended that you set a
[MaxForce](LineForce.md) threshold to prevent infinite force if the
attachments align precisely.

#### Reactionary Force

By default, the constraint only applies force to
[Attachment0](Constraint.md), while
[Attachment1](Constraint.md) remains unaffected. However, force
can be applied to both attachments in **equal and opposite directions** by
enabling [ReactionForceEnabled](LineForce.md).


**Inherits:** [Constraint](Constraint.md)

**Memory Category:** BaseParts

## Properties

### LineForce.ApplyAtCenterOfMass

Whether force is applied at the center of mass of the parent assembly.


When `true`, force is applied at the center of mass of the parent assembly
of [Attachment0](LineForce.md), and the line determining the
direction of the force will start at the said center of mass. When
`false`, force is applied at [Attachment0](LineForce.md) and
the line determining the direction will also start at
[Attachment0](LineForce.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** LineForce

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### LineForce.InverseSquareLaw

When `true`, the force magnitude is multiplied by the inverse square of
the distance.


When `true`, the force magnitude is multiplied by the inverse square of
the distance.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** LineForce

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### LineForce.Magnitude

The magnitude of the force.


The magnitude of the force.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** LineForce

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### LineForce.MaxForce

Maximum absolute force that can be applied.


The maximum absolute force that can be applied. This property is enabled
only when [InverseSquareLaw](LineForce.md) is also
enabled. This property is mainly used to address the issue that the force
of the body mover becomes infinite the closer the two attachments are,
causing explosions that can't be prevented by scripts. This property
bounds the force's absolute value.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** LineForce

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### LineForce.ReactionForceEnabled

Enables an equal and opposite reaction force on the parent of
[Attachment1](Constraint.md).


Enables a reaction force (equal an opposite) to be applied to the parent
of [Attachment1](Constraint.md). By default line force only
applies a force on the parent of
[Attachment0](Constraint.md) and uses
[Attachment1](Constraint.md) as the target direction without
any dynamic relationship.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** LineForce

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#lineforce) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
