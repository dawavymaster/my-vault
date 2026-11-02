---
title: Constraint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Constraint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Constraint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Constraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Constraint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The base class for constraint-based objects.


The base class for constraint-based objects. See
[mover constraints](../../../physics/mover-constraints.md) and
[mechanical constraints](../../../physics/mechanical-constraints.md) for more
details.


**Inherits:** [Instance](Instance.md)

**Descendants:** [AnimationConstraint](AnimationConstraint.md), [AlignOrientation](AlignOrientation.md), [AlignPosition](AlignPosition.md), [AngularVelocity](AngularVelocity.md), [BallSocketConstraint](BallSocketConstraint.md), [HingeConstraint](HingeConstraint.md), [LineForce](LineForce.md), [LinearVelocity](LinearVelocity.md), [PlaneConstraint](PlaneConstraint.md), [RigidConstraint](RigidConstraint.md), [RodConstraint](RodConstraint.md), [RopeConstraint](RopeConstraint.md), [SlidingBallConstraint](SlidingBallConstraint.md), [SpringConstraint](SpringConstraint.md), [Torque](Torque.md), [TorsionSpringConstraint](TorsionSpringConstraint.md), [UniversalConstraint](UniversalConstraint.md), [VectorForce](VectorForce.md)

**Tags:** ["NotCreatable"]

**Memory Category:** BaseParts

## Properties

### Constraint.Active

Indicates if the constraint is currently active in the world.


This property is `true` if the constraint and both of its parts are in the
[Workspace](Workspace.md) and the constraint's [Constraint.Enabled](Constraint.md) property
is `true`.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### Constraint.Attachment0

The [Attachment](Attachment.md) that is connected to
[Constraint.Attachment1](Constraint.md).


The [Attachment](Attachment.md) that is connected to [Constraint.Attachment1](Constraint.md)


**Type:** Attachment

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Attachments

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### Constraint.Attachment1

The [Attachment](Attachment.md) that is connected to
[Constraint.Attachment0](Constraint.md).


The [Attachment](Attachment.md) that is connected to [Constraint.Attachment0](Constraint.md)


**Type:** Attachment

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Attachments

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### Constraint.Color

The color of the constraint.


The color of the constraint.


**Type:** BrickColor

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### Constraint.Enabled

Toggles whether or not the constraint is enabled.


Toggles whether or not the constraint is enabled.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### Constraint.Visible

Toggles the constraint's visibility.


Toggles the constraint's visibility.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

## Methods

### Constraint:GetDebugAppliedForce

**Parameters**

- bodyId (`int`): 

**Returns**

- result (`Vector3`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This method should not be used in new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### Constraint:GetDebugAppliedTorque

**Parameters**

- bodyId (`int`): 

**Returns**

- result (`Vector3`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This method should not be used in new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#constraint) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
