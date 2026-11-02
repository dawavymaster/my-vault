---
title: Keyframe:RemoveMarker — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Keyframe/methods/Keyframe:RemoveMarker
owner: Keyframe
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Keyframe.yaml
source_sha256: f8a53291884390a95c492283e737db48c50a27e5cc52fc9f07f3355f72bdc0c3
member_sha256: e4e1ace77a02266b9ee0eb4970ab6c5b95f8a83e1d9fb70225b083f7fcfac11d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Keyframe.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Keyframe:RemoveMarker — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Keyframe.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#keyframe) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Keyframe:RemoveMarker(marker: Instance) -> ()
```

Removes a [KeyframeMarker](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeMarker.md) from the [Keyframe](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Keyframe.md) by settings its
[Instance.Parent](../Instance/Parent%20-%20property.md) to `nil`.

This function removes a [KeyframeMarker](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeMarker.md) from the [Keyframe](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Keyframe.md)
by settings its [Instance.Parent](../Instance/Parent%20-%20property.md) to `nil`.

The KeyframeMarker's [Instance.Parent](../Instance/Parent%20-%20property.md) is set to `nil` but it is not
destroyed. This means, provided the marker is referenced it can be
re-parented later.

Note, this function will not error when an instance other than a
KeyframeMarker is given as the parameter.

#### More about Keyframes

[Keyframe](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Keyframe.md) names do not need to be unique. For example, if an
Animation has three keyframes named "Particles" the connected event
returned by [AnimationTrack:GetMarkerReachedSignal()](../AnimationTrack/GetMarkerReachedSignal%20-%20method.md) will fire each
time one of these keyframes is reached.

[Keyframe](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Keyframe.md) names can be set in the Roblox Animation Editor when
creating or editing an animation. They cannot however be set by a
[Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) on an existing animation prior to playing it.

See also:

- [Keyframe:AddMarker()](AddMarker%20-%20method.md)
- [Keyframe:GetMarkers()](GetMarkers%20-%20method.md)
- [AnimationTrack:GetMarkerReachedSignal()](../AnimationTrack/GetMarkerReachedSignal%20-%20method.md)

### Parameters

**marker** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The marker being removed from the [Keyframe](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Keyframe.md).

### Returns

**Result 1** — `()`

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
  "add-marker-remove-marker"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Keyframe.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Keyframe#RemoveMarker) · [Exact member record](../../../Records/Members/c127e3ef6696dcc36a64.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
