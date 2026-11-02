---
title: Pose — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Pose.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Pose.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Pose

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Pose.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Holds the [CFrame](../datatypes/CFrame.md) applied to the [Motor6D](Motor6D.md) connected to its
associated [BasePart](BasePart.md). The part which is controlled depends on the name
of the Pose.


A Pose holds the [CFrame](../datatypes/CFrame.md) applied to the [Motor6D](Motor6D.md) connected to
its associated [BasePart](BasePart.md). The part which is controlled depends on the
name of the Pose.

Poses are the fundamental building blocks of animations and, with `Keyframes`,
make up `KeyframeSequences`.

## Poses, joints and hierarchy

Although a Pose is assigned to a [BasePart](BasePart.md) by name, the object
manipulated during animation playback is actually the [Motor6D](Motor6D.md)
connected to this part. Animation rigs branch out from the model's root part
through such joints.

In an
[R15 character rig](../../../avatar/character-bodies/specifications.md#rigging),
the root part is the HumanoidRootPart. The LowerTorso is connected to the
HumanoidRootPart by the a motor named 'Root'. Therefore, the [CFrame](../datatypes/CFrame.md)
of a Pose named 'LowerTorso' in a [Keyframe](Keyframe.md) would be applied to the
motor named 'Root', and not the LowerTorso itself.

Poses are arranged in a [Keyframe](Keyframe.md) based on joint hierarchy. This means,
the Pose's [CFrame](../datatypes/CFrame.md) is applied to the motor connecting the part
associated with the pose to the part associated with the pose's parent. See
below for a visual example of the structure of Poses on a R15 character.

## Pose CFrame

The Roblox animation system applies [Pose.CFrame](Pose.md) to the corresponding
[Motor6D](Motor6D.md) by manipulating the relative transformation of the motor, the
[Motor6D.Transform](Motor6D.md) property. The original [C0](JointInstance.md)
and [C1](JointInstance.md) values are not changed.


**Inherits:** [PoseBase](PoseBase.md)

**Memory Category:** Animation

**Code Samples:** ["Keyframe-Generate-Poses", "Keyframe-Reset-Poses"]

## Properties

### Pose.CFrame

This [CFrame](../datatypes/CFrame.md) applies to the [Motor6D](Motor6D.md) corresponding with
the [Pose](Pose.md) when the [Motor6D.Transform](Motor6D.md) is changed.


This [CFrame](../datatypes/CFrame.md) applies to the [Motor6D](Motor6D.md) corresponding with
the [Pose](Pose.md) when the [Motor6D.Transform](Motor6D.md) is changed. The
original [Motor6D.C0](Motor6D.md) and [Motor6D.C1](Motor6D.md) values are not changed.

[Pose](Pose.md) objects are arranged in a [Keyframe](Keyframe.md) based on joint
hierarchy. This means, that the [Pose.CFrame](Pose.md) is applied to the
motor connecting the part associated with the pose to the part associated
with the pose's parent.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### Pose.MaskWeight

**Type:** float

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This property is deprecated. Use the `Class.AnimationTrack:AdjustWeight()`
function when blending multiple animations.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Animation"]

## Methods

### Pose:AddSubPose

Adds a sub [Pose](Pose.md) to the [Pose](Pose.md) by parenting it.


Adds a sub [Pose](Pose.md) to the [Pose](Pose.md) by parenting it to it. It is
functionally identical to setting the new pose's [Instance.Parent](Instance.md)
to the pose.

Note, this function will not error when an instance other than a
[Pose](Pose.md) is given as the pose parameter and will parent it
successfully.


**Code Samples:** ["Keyframe-Add-Remove-Pose"]

**Parameters**

- pose (`Instance`): The [Pose](Pose.md) to be added.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### Pose:GetSubPoses

Returns an array containing all sub [Poses](Pose.md) that have been
added to a [Pose](Pose.md).


Returns an array containing all sub [Poses](Pose.md) that have been
added to a [Pose](Pose.md). This is functionally the same as using the
[Instance:GetChildren()](Instance.md) function on the [Pose](Pose.md).

Note: this function returns all children of the [Pose](Pose.md), including
non [Pose](Pose.md) [Instances](Instance.md) if any are present.


**Code Samples:** ["Keyframe-Reset-Poses"]

**Returns**

- result (`Instances`): An array of sub [Poses](Pose.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### Pose:RemoveSubPose

Removes a sub [Pose](Pose.md) from the [Pose](Pose.md) by parenting it to `nil`.


Removes a sub [Pose](Pose.md) from the [Pose](Pose.md) by parenting it to `nil`.
This is functionally identical to setting the new pose's
[Instance.Parent](Instance.md) to `nil`.

Note: If an [Instance](Instance.md) other than [Pose](Pose.md) is used as a
[Pose](Pose.md) parameter, this function removes that [Instance](Instance.md) and
does not provide an error.


**Code Samples:** ["Keyframe-Add-Remove-Pose"]

**Parameters**

- pose (`Instance`): The [Pose](Pose.md) to be removed.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#pose) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
