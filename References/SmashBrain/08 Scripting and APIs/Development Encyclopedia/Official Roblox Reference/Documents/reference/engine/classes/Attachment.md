---
title: Attachment — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Attachment.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Attachment.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Attachment

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Attachment.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Defines a point and orientation relative to an ancestor [PVInstance](PVInstance.md),
[Bone](Bone.md), or another [Attachment](Attachment.md).


An `Attachment` defines a point and orientation relative to an ancestor
[PVInstance](PVInstance.md), [Bone](Bone.md), or another `Attachment`. The offset is
stored in the [CFrame](Attachment.md) property. The offset can also
be set through other properties, such as
[WorldCFrame](Attachment.md).

If no ancestral [PVInstance](PVInstance.md) or [Attachment](Attachment.md) exists, then
[CFrame](Attachment.md) and
[WorldCFrame](Attachment.md) are the same.

Attachments are used by several kinds of [Constraints](Constraint.md) and
are also valid alternatives to [BasePart](BasePart.md) as a parent for objects such
as:

- [ParticleEmitters](ParticleEmitter.md) which will emit particles from the
  attachment's specific position/orientation instead of the [BasePart](BasePart.md)
  bounds.

- Light-emitting objects like [PointLight](PointLight.md) and [SpotLight](SpotLight.md) which
  will shine from the attachment's position/orientation instead of the
  [BasePart](BasePart.md) center.

- [AudioEmitter](AudioEmitter.md) which will use the attachment's position as the audio's
  point of emission.


**Inherits:** [Instance](Instance.md)

**Descendants:** [Bone](Bone.md)

**Memory Category:** Instances

## Properties

### Attachment.Axis

Direction of the **X** axis of the attachment, represented as a unit
[Vector3](../datatypes/Vector3.md).


Direction of the **X** axis of the attachment, represented as a unit
[Vector3](../datatypes/Vector3.md). Together with
[SecondaryAxis](Attachment.md), this property defines the
orientation of the attachment. Setting `Axis` automatically re-projects
`SecondaryAxis` onto the plane perpendicular to the new axis so the two
always remain orthogonal.

The default value is `(1, 0, 0)`.


**Type:** Vector3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Derived Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### Attachment.CFrame

[CFrame](../datatypes/CFrame.md) offset of the attachment.


The [CFrame](../datatypes/CFrame.md) offset of the attachment. Changes to this property
will reflect onto the [Position](Attachment.md) and
[Rotation](Attachment.md) properties of this object. Similarly,
a change to either of those properties will reflect onto this property.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Transform

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### Attachment.Orientation

Orientation of the attachment relative to the orientation of its parent.


Orientation of the attachment relative to the orientation of its parent.
Rotations are in **Z**,&nbsp;**X**,&nbsp;**Y** order.


**Type:** Vector3

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Transform

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### Attachment.Position

Positional offset of the attachment, relative to the position and
orientation of its parent.


Positional offset of the attachment, relative to the position and
orientation of its parent. This value corresponds to the translational
component of [CFrame](Attachment.md); changing either property
updates the other. The offset is expressed in the local coordinate space
of the parent [BasePart](BasePart.md), [Bone](Bone.md), or [Attachment](Attachment.md).

The default value is `(0, 0, 0)`.


**Type:** Vector3

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Transform

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### Attachment.Rotation

Rotation of the attachment relative to the rotation of its parent.


Rotation of the attachment relative to the rotation of its parent.
Rotations are in **Z**,&nbsp;**Y**,&nbsp;**X** order.


**Type:** Vector3

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This property is deprecated and should not be used in new work. See
`Class.Attachment.Orientation|Orientation` instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Transform

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### Attachment.SecondaryAxis

Direction of the **Y** axis of the attachment, represented as a unit
[Vector3](../datatypes/Vector3.md).


Direction of the **Y** axis of the attachment, represented as a unit
[Vector3](../datatypes/Vector3.md). Together with [Axis](Attachment.md), this
property defines the orientation of the attachment. When set, the value is
projected onto the plane perpendicular to `Axis` so the two axes always
remain orthogonal; the resulting stored value may therefore differ from
the value you assign.

The default value is `(0, 1, 0)`.


**Type:** Vector3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Derived Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### Attachment.Visible

Toggles the in-experience visibility of the attachment.


Toggles the in-experience visibility of the attachment. When set to
`true`, the attachment renders as a small green sphere at its world
position during gameplay. This is useful for debugging constraint setups
or verifying attachment placement without needing Studio's constraint
detail overlays.

The default value is `false`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Attachment.WorldAxis

Direction of the **X** axis of the attachment relative to the world,
represented as a unit [Vector3](../datatypes/Vector3.md) with a length of 1.


Direction of the **X** axis of the attachment relative to the world,
represented as a unit [Vector3](../datatypes/Vector3.md) with a length of 1. This is the
world-space equivalent of [Axis](Attachment.md), computed by
transforming the local axis through the parent's [CFrame](../datatypes/CFrame.md).
Setting this property converts the supplied direction into the parent's
local space and updates `Axis` accordingly.


**Type:** Vector3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Derived World Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### Attachment.WorldCFrame

The exact [CFrame](../datatypes/CFrame.md) of the attachment in world space coordinates.


The exact [CFrame](../datatypes/CFrame.md) of the attachment in world space coordinates,
independent of its parent. The value of this property is equivalent to
multiplying the [CFrame](../datatypes/CFrame.md) of the attachment's parent by its own
[CFrame](../datatypes/CFrame.md).


**Type:** CFrame

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Derived World Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### Attachment.WorldOrientation

Orientation of the attachment relative to the world rather than its own
parent.


Orientation of the attachment relative to the world rather than its own
parent. Rotations are in **Z**,&nbsp;**X**,&nbsp;**Y** order.


**Type:** Vector3

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Derived World Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### Attachment.WorldPosition

Position of the attachment relative to the world rather than its own
parent.


Position of the attachment relative to the world rather than its own
parent. This is the world-space equivalent of
[Position](Attachment.md), computed by transforming the local
offset through the parent's [CFrame](../datatypes/CFrame.md). Setting this property
converts the supplied position into the parent's local space and updates
`Position` accordingly.


**Type:** Vector3

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Derived World Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### Attachment.WorldRotation

Rotation of the attachment relative to the world rather than its own
parent.


Rotation of the attachment relative to the world rather than its own
parent.


**Type:** Vector3

**Tags:** ["Hidden", "ReadOnly", "NotReplicated", "Deprecated"]

**Deprecation Message:** This item has been superseded by
`Class.Attachment.WorldOrientation|WorldOrientation` which should be used
in new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Derived World Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### Attachment.WorldSecondaryAxis

Direction of the **Y** axis of the attachment relative to the world,
represented as a unit [Vector3](../datatypes/Vector3.md) with a length of 1.


Direction of the **Y** axis of the attachment relative to the world,
represented as a unit [Vector3](../datatypes/Vector3.md) with a length of 1. This is the
world-space equivalent of [SecondaryAxis](Attachment.md),
computed by transforming the local secondary axis through the parent's
[CFrame](../datatypes/CFrame.md). Setting this property converts the supplied direction
into the parent's local space and updates `SecondaryAxis` accordingly.


**Type:** Vector3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Derived World Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

## Methods

### Attachment:GetAxis

Returns the value of the attachment's [Axis](Attachment.md).


Returns the value of the attachment's [Axis](Attachment.md).


**Returns**

- result (`Vector3`): The direction of the X axis as a unit [Vector3](../datatypes/Vector3.md) in the
attachment's local space.


**Tags:** ["Deprecated"]

**Deprecation Message:** This method is deprecated and should not be used in new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Attachment:GetConstraints

Returns a list of [Constraints](Constraint.md) connected to the
attachment.


Returns a list of [Constraints](Constraint.md) that use this attachment
as either [Attachment0](Constraint.md) or
[Attachment1](Constraint.md). The returned array is a
snapshot at the time of the call; subsequent changes to constraint
connections are not reflected in a previously returned array.


**Returns**

- result (`List<Constraint>`): An array of [Constraint](Constraint.md) objects that are connected to this
attachment.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Attachment:GetSecondaryAxis

Returns the value of the attachment's
[SecondaryAxis](Attachment.md).


Returns the value of the attachment's
[SecondaryAxis](Attachment.md).


**Returns**

- result (`Vector3`): The direction of the Y axis as a unit [Vector3](../datatypes/Vector3.md) in the
attachment's local space.


**Tags:** ["Deprecated"]

**Deprecation Message:** This method is deprecated and should not be used in new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Attachment:SetAxis

Sets the value of the attachment's [Axis](Attachment.md).


Sets the value of the attachment's [Axis](Attachment.md).


**Parameters**

- axis (`Vector3`): The [Vector3](../datatypes/Vector3.md) to set as the X-axis direction of the
attachment.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This method is deprecated and should not be used in new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Attachment:SetSecondaryAxis

Sets the value of the attachment's
[SecondaryAxis](Attachment.md).


Sets the value of the attachment's
[SecondaryAxis](Attachment.md).


**Parameters**

- axis (`Vector3`): The [Vector3](../datatypes/Vector3.md) to set as the Y-axis direction of the
attachment.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This method is deprecated and should not be used in new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#attachment) — 13 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
