---
title: RopeConstraint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/RopeConstraint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RopeConstraint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RopeConstraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RopeConstraint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Simulates rope dynamics, preventing two attachments from separating further
than a defined length.


A **RopeConstraint** prevents two attachments from separating further than a
defined [Length](RopeConstraint.md). The attachments can move closer
together than this length and both can freely rotate. This constraint can also
be powered to behave as a motorized winch.

When configuring this constraint, it may be helpful to study
[Roblox Units](../../../physics/units.md) to understand how Roblox units
compare to metric units.

#### Winch

If a rope's [WinchEnabled](RopeConstraint.md) property is
enabled, it attempts to translate the attachments to a set separation
specified by [WinchTarget](RopeConstraint.md), effectively the
target length of the rope in studs. This translation is controlled by
[WinchSpeed](RopeConstraint.md),
[WinchResponsiveness](RopeConstraint.md), and
[WinchForce](RopeConstraint.md).

Note that [WinchSpeed](RopeConstraint.md) must be a **positive**
value, used to either contract or extend the rope length to
[WinchTarget](RopeConstraint.md). Setting a negative speed will
revert to 0, not reverse the winch servo direction.


**Inherits:** [Constraint](Constraint.md)

**Memory Category:** BaseParts

## Properties

### RopeConstraint.CurrentDistance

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

### RopeConstraint.Length

The maximum distance apart the two [Attachments](Attachment.md) can be.


The maximum distance apart the two [Attachments](Attachment.md) can be.
Measured in studs.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Rope

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### RopeConstraint.Restitution

Elasticity of the [Attachments](Attachment.md) connected by the
constraint when reaching the maximum defined
[Length](RopeConstraint.md). Constrained between 0 and 1.


Elasticity of the [Attachments](Attachment.md) connected by the
constraint when reaching the maximum defined
[Length](RopeConstraint.md). Constrained between 0 and 1.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Rope

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### RopeConstraint.Thickness

The visualized thickness of the [RopeConstraint](RopeConstraint.md).


The visualized thickness of the [RopeConstraint](RopeConstraint.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### RopeConstraint.WinchEnabled

Enables the winch motor.


Enables the winch motor which has the effect or reeling in/out the length
of the rope to [WinchTarget](RopeConstraint.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Rope

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### RopeConstraint.WinchForce

The maximum force that the winch motor can apply.


The maximum force that the winch motor can apply.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Winch

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### RopeConstraint.WinchResponsiveness

The sharpness of the winch motor in reaching the
[WinchTarget](RopeConstraint.md).


The sharpness of the winch motor in reaching the
[WinchTarget](RopeConstraint.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Winch

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### RopeConstraint.WinchSpeed

A positive desired velocity at which the winch motor changes the rope
length.


A positive desired velocity at which the winch motor changes the rope
length.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Winch

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### RopeConstraint.WinchTarget

The target length for the winch motor.


The target length for the winch motor.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Winch

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#ropeconstraint) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
