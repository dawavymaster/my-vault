---
title: AnimationTrack:AdjustWeight — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AnimationTrack/methods/AnimationTrack:AdjustWeight
owner: AnimationTrack
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AnimationTrack.yaml
source_sha256: ec10cd0f8e13fc44e65dc673b504744493f8047b4c422f833f143931f7e5e899
member_sha256: 84739667237dad4be8b41d5f294bef83aa6d9b52c950d0c7f9cdb41c1492e746
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationTrack.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AnimationTrack:AdjustWeight — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#animationtrack) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AnimationTrack:AdjustWeight(weight: float = 1, fadeTime: float = 0.100000001) -> ()
```

Changes the weight of an animation, with the optional `fadeTime` parameter
determining how long it takes for [AnimationTrack.WeightCurrent](WeightCurrent%20-%20property.md) to
reach [AnimationTrack.WeightTarget](WeightTarget%20-%20property.md).

Changes the weight of an animation, with the optional `fadeTime` parameter
determining how long it takes for [AnimationTrack.WeightCurrent](WeightCurrent%20-%20property.md) to
reach [AnimationTrack.WeightTarget](WeightTarget%20-%20property.md).

When weight is set in an [AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) it does not change
instantaneously but moves from [AnimationTrack.WeightCurrent](WeightCurrent%20-%20property.md) to
[AnimationTrack.WeightTarget](WeightTarget%20-%20property.md). The time it takes to do this is
determined by the `fadeTime` parameter given when the animation is played,
or the weight is adjusted.

The animation weighting system is used to determine how
[AnimationTracks](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) playing at the same priority are
blended together. The default weight is `1`, and no movement will be
visible on an [AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) with a weight of `0`. The pose that
is shown at any point in time is determined by the weighted average of all
the [Poses](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Pose.md) and the [AnimationTrack.WeightCurrent](WeightCurrent%20-%20property.md) of
each [AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md). See below for an example of animation
blending in practice. In most cases blending animations is not required
and using [AnimationTrack.Priority](Priority%20-%20property.md) is more suitable.

### Parameters

**weight** — `float`

Default field: `1`.

The weight the animation is to be changed to.

**fadeTime** — `float`

Default field: `0.100000001`.

The duration of time that the animation will fade between the old
weight and the new weight for.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "CustomLuaState"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Animation"
  ],
  "simulationAccess": true
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "AnimationTrack-Change-Weight"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationTrack.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#AdjustWeight) · [Exact member record](../../../Records/Members/200d725f6f4923dd16d4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
