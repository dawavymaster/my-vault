---
title: Bone — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Bone.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Bone.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Bone

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Bone.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Bones are non-rendered objects that drive the movement of one or more parts
for the purposes of animation, or creating clothing and characters.


Bones are non-rendered objects that drive the movement of one or more parts
for the purposes of animation, or creating clothing and characters. Bones are
part of a [Model](Model.md) or [MeshPart](MeshPart.md) object's skeletal **rig** that you
typically access and animate through the
[Animation Editor](../../../animation/editor.md).

Rigs are created during the modeling process in third-party software such as
Blender or Maya. After importing the rigged model into Studio, you can add the
model directly to your experience, or save and share the model as an asset.
See [Rigging](../../../art/modeling/rigging.md) for more details on creating
and using rigged models.

Note that you can parent [Bones](Bone.md) under other [Bones](Bone.md) and
parts. When parenting a bone to another bone, the child bone's world position
will be relative to the parent bone's position, and the hierarchy of parented
[Bone](Bone.md) objects can change the behavior of affected parts during posing
or animation.

##### Relationship with Motor6D

To support animations with older rigs using joints, such as [Motor6D](Motor6D.md),
you can use the [Bone.Transform](Bone.md) property in the same way as
[Motor6D.Transform](Motor6D.md). Roblox uses the offset of the bones from the
default pose to drive an animation, and bones are not replicated or
serialized.

##### Bone.CFrame

Bones inherit the [CFrame](Attachment.md) property of
[Attachments](Attachment.md) which Roblox uses as the bone's reference
position. The inherited [WorldCFrame](Attachment.md) and other
world properties return the initial un-transformed position.


**Inherits:** [Attachment](Attachment.md)

**Memory Category:** Instances

## Properties

### Bone.Transform

Determines the current animated offset of the bone in its local space.


**Transform** determines the current animated offset of the bone relative
to its [CFrame](Attachment.md). This property is set by Roblox
when animations on skinned meshes are played, although it can be
manipulated manually in a manner similar to [Motor6D.Transform](Motor6D.md).

See also:

- [Motor6D.Transform](Motor6D.md), a property which plays a similar role in
  character rig animation
- [TransformedCFrame](Bone.md) and
  [TransformedWorldCFrame](Bone.md), whose values
  are partially determined by this property


**Type:** CFrame

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Transform

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic", "Animation"]

### Bone.TransformedCFrame

Describes the combined [CFrame](Attachment.md) offset of the bone
and the current animation offset in the bone local space.


**TransformedCFrame** describes the combined
[CFrame](Attachment.md) offset of the bone and the current
animation offset ([Transform](https://create.roblox.com/docs/reference/engine/classes/Bone.md%29) in the bone's local
space.

See also:

- [Transform](Bone.md), a property which partially determines
  this property's value
- [Bone.TransformedWorldCFrame](Bone.md), a world-space variant of this
  property


**Type:** CFrame

**Tags:** ["Hidden", "ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Derived Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic", "Animation"]

### Bone.TransformedWorldCFrame

Describes the combined [CFrame](Attachment.md) offset of the bone
and the current animation offset in world space.


**TransformedWorldCFrame** describes the combined
[CFrame](Attachment.md) offset of the bone and the current
animation offset ([Transform](https://create.roblox.com/docs/reference/engine/classes/Bone.md%29) in world space.

See also:

- [Transform](Bone.md), a property which partially determines
  this property's value
- [Bone.TransformedCFrame](Bone.md), a local-space variant of this property


**Type:** CFrame

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** Unsafe

**Category:** Derived World Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic", "Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#bone) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
