---
title: SpringConstraint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SpringConstraint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SpringConstraint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SpringConstraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SpringConstraint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Simulates spring and damper behavior between two attachments.


A **SpringConstraint** applies a force to its [Attachments](Attachment.md)
based on spring and damper behavior. This constraint, along with a
[CylindricalConstraint](CylindricalConstraint.md), is ideal for building vehicle suspension.

Note that if this constraint attaches one part (**A**) to another part (**B**)
that is anchored or connected to an anchored part (**Z**), part **A** will not
be locally simulated when interacting with a player.

When configuring this constraint, it may be helpful to study
[Roblox Units](../../../physics/units.md) to understand how Roblox units
compare to metric units.

#### Free Length

[FreeLength](SpringConstraint.md) defines the natural resting
length of the spring. If the attachments are further apart than the free
length, they are forced together; if the attachments are closer together than
the free length, they are forced apart.

#### Damping

The [Damping](SpringConstraint.md) value controls how fast the
spring's oscillation dies down. A value of 0 allows the spring to oscillate
endlessly, while higher values bring the spring to a rest more quickly.

#### Stiffness

[Stiffness](SpringConstraint.md) sets the strength of the spring.
Higher values create a spring that responds with more force when its
attachments are closer together or further apart than
[FreeLength](SpringConstraint.md).

#### Limits

Enabling the [LimitsEnabled](SpringConstraint.md) property
exposes the [MinLength](SpringConstraint.md) and
[MaxLength](SpringConstraint.md) values for setting the minimum
and maximum length of the spring. If the spring's attachments reach these
limits, they stop moving apart from one another without restitution.


**Inherits:** [Constraint](Constraint.md)

**Memory Category:** BaseParts

## Properties

### SpringConstraint.Coils

The number of coils visualized on the [SpringConstraint](SpringConstraint.md).


The number of coils visualized on the [SpringConstraint](SpringConstraint.md). This can
only be set between 0 and 8.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SpringConstraint.CurrentLength

The current distance between the constraint's
[Attachments](Attachment.md).


The current distance between the constraint's
[Attachments](Attachment.md).


**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Derived

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SpringConstraint.Damping

Damping constant for the [SpringConstraint](SpringConstraint.md). Multiplied to the
velocity of the constraint's [Attachments](Attachment.md) to reduce the
spring force applied.


Damping constant for the [SpringConstraint](SpringConstraint.md). Multiplied to the
velocity of the constraint's [Attachments](Attachment.md) to reduce the
spring force applied.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Spring

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SpringConstraint.FreeLength

Natural resting length of the spring.


Natural resting length of the spring.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Spring

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SpringConstraint.LimitsEnabled

Sets whether the [SpringConstraint](SpringConstraint.md) enforces a minimum and maximum
length.


Sets whether the [SpringConstraint](SpringConstraint.md) enforces a minimum and maximum
length. If the constraint's [Attachments](Attachment.md) reach these
limits, they will simply stop moving apart from one another without
restitution. If you need restitution or elasticity at the ends of the
range of motion, you can combine a [SpringConstraint](SpringConstraint.md) with another
constraint that allows restitution at the end of its range, such as a
[PrismaticConstraint](PrismaticConstraint.md) or [RopeConstraint](RopeConstraint.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Spring

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SpringConstraint.MaxForce

The maximum force the [SpringConstraint](SpringConstraint.md) can apply on its
[Attachments](Attachment.md).


The maximum force the [SpringConstraint](SpringConstraint.md) can apply on its
[Attachments](Attachment.md). Some spring systems can give rise to
forces that grow fast leading to instability. In such cases it is
recommended to set MaxForce to a reasonable value.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Spring

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SpringConstraint.MaxLength

The maximum separation the SpringConstraint will allow if
[LimitsEnabled](SpringConstraint.md) is true.


The maximum separation the [SpringConstraint](SpringConstraint.md) will allow if
[LimitsEnabled](SpringConstraint.md) is true.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SpringConstraint.MinLength

The minimum separation the SpringConstraint will allow if
[LimitsEnabled](SpringConstraint.md) is true.


The minimum separation the [SpringConstraint](SpringConstraint.md) will allow if
[LimitsEnabled](SpringConstraint.md) is true.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SpringConstraint.Radius

The visualized radius of the spring's coils.


The visualized radius of the spring's coils.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SpringConstraint.Stiffness

The strength of the spring. The higher this value the more force will be
applied when the attachments are separated a different length than the
[FreeLength](SpringConstraint.md).


The strength of the spring. The higher this value the more force will be
applied when the attachments are separated a different length than the
[FreeLength](SpringConstraint.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Spring

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### SpringConstraint.Thickness

The visualized thickness of the spring's coils.


The visualized thickness of the spring's coils.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#springconstraint) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
