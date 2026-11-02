---
title: KeyframeMarker — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/KeyframeMarker.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/KeyframeMarker.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# KeyframeMarker

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/KeyframeMarker.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An instance meant to represent an event that will eventually be fired when a
[Keyframe](Keyframe.md) is hit.


A KeyframeMarker is an instance meant to represent an event that will
eventually be fired when a [Keyframe](Keyframe.md) is hit.

## Using a KeyframeMarker

KeyframeMarkers should always be parented to a Keyframe via setting the parent
directly or using the [Keyframe:AddMarker()](Keyframe.md) function of Keyframe.
KeyframeMarkers can also be removed directly or using the
[Keyframe:RemoveMarker()](Keyframe.md) function, and polled to check which markers
are attached to a specific Keyframe using [Keyframe:GetMarkers()](Keyframe.md).

Whenever a Keyframe is detected as an animation is running, there will be an
event fired for each KeyframeMarker that is parented to the Keyframe. These
events are identifiable by the name of the KeyframeMarker. You can retrieve
and listen to these events using the
[AnimationTrack.GetKeyframeMarkerReached](AnimationTrack.md) function. Optionally, you may
set the [KeyframeMarker.Value](KeyframeMarker.md) property of the KeyframeMarker in order
to pass along a value with the event being fired.

It inherits the [Keyframe.Name](Instance.md) property from
[Instance](Instance.md) and behaves identically. Names are used for identification
and do not need to be unique. When multiple `KeyframeMarker` instances with
the same name are attached to a [Keyframe](Keyframe.md), events such as the one
returned by [AnimationTrack:GetMarkerReachedSignal()](AnimationTrack.md) will fire for
every marker.

See also:

- [Keyframe](Keyframe.md), holds the [Poses](Pose.md) applied to joints in a
  [Model](Model.md) at a given point of time in an animation
- [AnimationTrack](AnimationTrack.md), controls the playback of an animation on a
  [Humanoid](Humanoid.md) or [AnimationController](AnimationController.md)
- [Animation](Animation.md), holds a reference to animation data required to play
  custom animations on characters or other models using the Roblox animation
  system


**Inherits:** [Instance](Instance.md)

**Memory Category:** Animation

**Code Samples:** ["get-keyframe-markers-attached-to-a-keyframe", "listening-to-keyframemarkers"]

## Properties

### KeyframeMarker.Value

A value that is specified for a [KeyframeMarker](KeyframeMarker.md).


A value that is specified for a [KeyframeMarker](KeyframeMarker.md). Whenever the
signal created from [AnimationTrack:GetMarkerReachedSignal()](AnimationTrack.md) gets
fired, this value will be passed into the connected function.

See also:

- [Keyframe](Keyframe.md), holds the [Poses](Pose.md) applied to joints in a
  [Model](Model.md) at a given point of time in an animation
- [AnimationTrack](AnimationTrack.md), controls the playback of an animation on a
  [Humanoid](Humanoid.md) or [AnimationController](AnimationController.md)


**Code Samples:** ["get-keyframe-markers-attached-to-a-keyframe", "add-marker-remove-marker"]

**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#keyframemarker) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
