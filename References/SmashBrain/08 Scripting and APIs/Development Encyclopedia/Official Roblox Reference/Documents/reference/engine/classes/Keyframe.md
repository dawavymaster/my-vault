---
title: Keyframe — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Keyframe.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Keyframe.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Keyframe

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Keyframe.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A Keyframe holds the [Poses](Pose.md) applied to joints in a [Model](Model.md)
at a given point of time in an animation. [Keyframes](Keyframe.md) are
interpolated between during animation playback.


A Keyframe holds the [Poses](Pose.md) applied to joints in a [Model](Model.md)
at a given point of time in an animation. [Keyframes](Keyframe.md) are
interpolated between during animation playback.

Note, in most cases developers do not need to manipulate
[KeyframeSequences](KeyframeSequence.md) as the animation editor covers most
animation functionality. However, in some cases a developer may wish to
generate an animation from a [Script](Script.md) or build their own plugin.

## Structure

Keyframes are held within a [KeyframeSequence](KeyframeSequence.md) and contain [Pose](Pose.md)
objects. The poses are named in accordance with the [BaseParts](BasePart.md)
they correspond to and are structured in terms of joint hierarchy. This means
each [Pose](Pose.md) is parented to the [Pose](Pose.md) corresponding to the part it
is attached to.

Note, as [Poses](Pose.md) are named in accordance with the
[BaseParts](BasePart.md) they correspond to, animations require distinct
part names to play correctly.

## Interpolation

During animation playback the poses in different keyframes are interpolated
between. This allows a smooth animation to be created without needing to
define every frame. Note, the style of interpolation is determined in the
[Pose](Pose.md) object. The Keyframe object merely holds the [Poses](Pose.md)
at a defined point of time in the animation ([Keyframe.Time](https://create.roblox.com/docs/reference/engine/classes/Keyframe.md%29).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Animation

**Code Samples:** ["Keyframe-Generate-Poses"]

## Properties

### Keyframe.Time

The [Keyframe](Keyframe.md) time position (in seconds) in an animation. This
determines the time at which the [Poses](Pose.md) inside the keyframe
will be shown.


This property gives the [Keyframe](Keyframe.md) time position (in seconds) in an
animation. This determines the time at which the [Poses](Pose.md) inside
the keyframe will be shown.

Note the [Keyframe](Keyframe.md) with the highest time value in a
[KeyframeSequence](KeyframeSequence.md) is used to determine the length of the animation.


**Code Samples:** ["Get-KeyframeSequence-Length"]

**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

## Methods

### Keyframe:AddMarker

Adds a [KeyframeMarker](KeyframeMarker.md) to the [Keyframe](Keyframe.md) by parenting it to
the keyframe.


This function adds a [KeyframeMarker](KeyframeMarker.md) to the [Keyframe](Keyframe.md) by
parenting it to the keyframe. It is functionally identical to setting the
marker's [Instance.Parent](Instance.md) to the Keyframe.

Note, this function will not error when an instance other than a
KeyframeMarker is given as the parameter and will parent it successfully.

#### More about Keyframes

[Keyframe](Keyframe.md) names do not need to be unique. For example, if an
Animation has three keyframes named "Particles" the connected event
returned by [AnimationTrack:GetMarkerReachedSignal()](AnimationTrack.md) will fire each
time one of these keyframes is reached.

[Keyframe](Keyframe.md) names can be set in the Roblox Animation Editor when
creating or editing an animation. They cannot however be set by a
[Script](Script.md) on an existing animation prior to playing it.

See also:

- [Keyframe:RemoveMarker()](Keyframe.md)
- [Keyframe:GetMarkers()](Keyframe.md)
- [AnimationTrack:GetMarkerReachedSignal()](AnimationTrack.md)


**Code Samples:** ["add-marker-remove-marker"]

**Parameters**

- marker (`Instance`): The [KeyframeMarker](KeyframeMarker.md) being parented to the [Keyframe](Keyframe.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### Keyframe:AddPose

Adds a [Pose](Pose.md) to the [Keyframe](Keyframe.md) by parenting it to the
keyframe.


This function adds a [Pose](Pose.md) to the [Keyframe](Keyframe.md) by parenting it
to the keyframe. It is functionally identical to setting the pose's
[Instance.Parent](Instance.md) to the keyframe.

Note, this function will not error when an instance other than a
[Pose](Pose.md) is given as the pose parameter and will parent it
successfully.


**Code Samples:** ["Keyframe-Generate-Poses", "Keyframe-Add-Remove-Pose"]

**Parameters**

- pose (`Instance`): The [Pose](Pose.md) to be added.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### Keyframe:GetMarkers

Returns an array containing all `KeyframeMarkers` that have been added to
the [Keyframe](Keyframe.md).


This function returns an array containing all
[KeyframeMarkers](KeyframeMarker.md) that have been added to the
[Keyframe](Keyframe.md). Note, this function will only return
[instances](Instance.md) of type KeyframeMarker.

#### More about Keyframes

[Keyframe](Keyframe.md) names do not need to be unique. For example, if an
Animation has three keyframes named "Particles" the connected event
returned by [AnimationTrack:GetMarkerReachedSignal()](AnimationTrack.md) will fire each
time one of these keyframes is reached.

[Keyframe](Keyframe.md) names can be set in the Roblox Animation Editor when
creating or editing an animation. They cannot however be set by a
[Script](Script.md) on an existing animation prior to playing it.

See also:

- [Keyframe:AddMarker()](Keyframe.md)
- [Keyframe:RemoveMarker()](Keyframe.md)
- [AnimationTrack:GetMarkerReachedSignal()](AnimationTrack.md)


**Code Samples:** ["get-keyframe-markers-attached-to-a-keyframe"]

**Returns**

- result (`List<KeyframeMarker>`): An array containing all [KeyframeMarkers](KeyframeMarker.md) that
have been added to the [Keyframe](Keyframe.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### Keyframe:GetPoses

Returns an array containing all [Poses](Pose.md) that have been added to
a [Keyframe](Keyframe.md).


This function returns an array containing all [Poses](Pose.md) that have
been added to a [Keyframe](Keyframe.md).


**Code Samples:** ["Keyframe-Reset-Poses"]

**Returns**

- result (`List<Pose>`): An array of [Poses](Pose.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### Keyframe:RemoveMarker

Removes a [KeyframeMarker](KeyframeMarker.md) from the [Keyframe](Keyframe.md) by settings its
[Instance.Parent](Instance.md) to `nil`.


This function removes a [KeyframeMarker](KeyframeMarker.md) from the [Keyframe](Keyframe.md)
by settings its [Instance.Parent](Instance.md) to `nil`.

The KeyframeMarker's [Instance.Parent](Instance.md) is set to `nil` but it is not
destroyed. This means, provided the marker is referenced it can be
re-parented later.

Note, this function will not error when an instance other than a
KeyframeMarker is given as the parameter.

#### More about Keyframes

[Keyframe](Keyframe.md) names do not need to be unique. For example, if an
Animation has three keyframes named "Particles" the connected event
returned by [AnimationTrack:GetMarkerReachedSignal()](AnimationTrack.md) will fire each
time one of these keyframes is reached.

[Keyframe](Keyframe.md) names can be set in the Roblox Animation Editor when
creating or editing an animation. They cannot however be set by a
[Script](Script.md) on an existing animation prior to playing it.

See also:

- [Keyframe:AddMarker()](Keyframe.md)
- [Keyframe:GetMarkers()](Keyframe.md)
- [AnimationTrack:GetMarkerReachedSignal()](AnimationTrack.md)


**Code Samples:** ["add-marker-remove-marker"]

**Parameters**

- marker (`Instance`): The marker being removed from the [Keyframe](Keyframe.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### Keyframe:RemovePose

Removes a [Pose](Pose.md) from the [Keyframe](Keyframe.md) by setting its
[Instance.Parent](Instance.md) to `nil`.


This function removes a [Pose](Pose.md) from the [Keyframe](Keyframe.md) by setting
its [Instance.Parent](Instance.md) to `nil` without destroying it. This means the
provided the pose is referenced and it can be re-parented later.

Note, this function will not error when an instance other than a
[Pose](Pose.md) is given as the pose parameter.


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
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#keyframe) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
