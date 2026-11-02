---
title: RodConstraint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/RodConstraint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RodConstraint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RodConstraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RodConstraint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Keeps two attachments separated by its defined
[Length](RodConstraint.md).


A **RodConstraint** keeps two attachments separated by its defined
[Length](RodConstraint.md). By default, both attachments can rotate
freely, although you can enable limits to restrict rotational tilt.

Note that if this constraint attaches one part (**A**) to another part (**B**)
that is anchored or connected to an anchored part (**Z**), part **A** will not
be locally simulated when interacting with a player.

#### Limits

You can limit rotation of the attachments within a cone, independently of each
other, by enabling the [LimitsEnabled](RodConstraint.md)
property and setting [LimitAngle0](RodConstraint.md) and
[LimitAngle1](RodConstraint.md) respectively.


**Inherits:** [Constraint](Constraint.md)

**Memory Category:** BaseParts

## Properties

### RodConstraint.CurrentDistance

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

### RodConstraint.Length

The distance apart at which the constraint attempts to keep its
[Attachments](Attachment.md).


The distance apart at which the constraint attempts to keep its
[Attachments](Attachment.md). Measured in studs.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Rod

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### RodConstraint.LimitAngle0

The maximum angle between the rod and
[Attachment0](Constraint.md) when
[LimitsEnabled](RodConstraint.md) is true.


This property determines the maximum angle between the rod and
[Attachment0](Constraint.md) when
[LimitsEnabled](RodConstraint.md) is true.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### RodConstraint.LimitAngle1

The maximum angle between the rod and
[Attachment1](Constraint.md) when
[LimitsEnabled](RodConstraint.md) is true.


This property determines the maximum angle between the rod and
[Attachment1](Constraint.md) when
[LimitsEnabled](RodConstraint.md) is true.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### RodConstraint.LimitsEnabled

Determines whether [LimitAngle0](RodConstraint.md) and
[LimitAngle1](RodConstraint.md) control the angles between
the rod and the respective attachments.


This property determines whether the
[LimitAngle0](RodConstraint.md) and
[LimitAngle1](RodConstraint.md) properties control the
angles between the rod and the respective attachments.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Rod

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### RodConstraint.Thickness

The visualized thickness of the [RodConstraint](RodConstraint.md).


The visualized thickness of the [RodConstraint](RodConstraint.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#rodconstraint) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
