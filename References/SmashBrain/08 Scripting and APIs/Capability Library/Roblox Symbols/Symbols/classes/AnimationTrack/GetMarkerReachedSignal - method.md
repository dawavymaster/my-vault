---
title: AnimationTrack:GetMarkerReachedSignal — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AnimationTrack/methods/AnimationTrack:GetMarkerReachedSignal
owner: AnimationTrack
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AnimationTrack.yaml
source_sha256: ec10cd0f8e13fc44e65dc673b504744493f8047b4c422f833f143931f7e5e899
member_sha256: f186484a9c213513de6ab338e3e4715e396059929566aa4adea436b25fdc6aa5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationTrack.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AnimationTrack:GetMarkerReachedSignal — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#animationtrack) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AnimationTrack:GetMarkerReachedSignal(name: string) -> RBXScriptSignal
```

Returns an [RBXScriptSignal](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptSignal.md) (event) that fires when a specified
[KeyframeMarker](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeMarker.md) has been hit in an [animation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animation.md).

This method returns an [RBXScriptSignal](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptSignal.md) (event) similar to the
[AnimationTrack.KeyframeReached](KeyframeReached%20-%20event.md) event, except it only fires when a
specified [KeyframeMarker](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeMarker.md) has been hit in an
[animation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animation.md). The difference allows for greater control of
when the event will fire.

To learn more about using this method, see
[here](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/animation/events.md).

#### See Also

- [KeyframeMarker](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeMarker.md)
- [AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md), controls the playback of an animation on a
  [Humanoid](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) or [AnimationController](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationController.md)
- [Keyframe](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Keyframe.md), holds the [Poses](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Pose.md) applied to joints in a
  [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md) at a given point of time in an animation
- [Keyframe:AddMarker()](../Keyframe/AddMarker%20-%20method.md)
- [Keyframe:RemoveMarker()](../Keyframe/RemoveMarker%20-%20method.md)
- [Keyframe:GetMarkers()](../Keyframe/GetMarkers%20-%20method.md)

### Parameters

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The name of the [KeyframeMarker](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeMarker.md) the signal is being created
for. Not to be confused with the name of the [Keyframe](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Keyframe.md).

### Returns

**Result 1** — `RBXScriptSignal` — [RBXScriptSignal](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptSignal.md)

The signal created and fired when the animation reaches the created
[KeyframeMarker](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeMarker.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Animation"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "listening-to-keyframemarkers"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationTrack.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#GetMarkerReachedSignal) · [Exact member record](../../../Records/Members/67127680f10eb41ce48e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
