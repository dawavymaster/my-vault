---
title: AnimationTrack:Play — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AnimationTrack/methods/AnimationTrack:Play
owner: AnimationTrack
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AnimationTrack.yaml
source_sha256: ec10cd0f8e13fc44e65dc673b504744493f8047b4c422f833f143931f7e5e899
member_sha256: 7a5547f0419748bc627d7e52e808b48795fb7d293fad1e3ad125cf577b90edcb
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationTrack.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AnimationTrack:Play — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#animationtrack) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AnimationTrack:Play(fadeTime: float = 0.100000001, weight: float = 1, speed: float = 1) -> ()
```

Plays the [AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md). Once called an [AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md)
will play with the specified `fadeTime`, weight and speed.

When [AnimationTrack:Play()](Play%20-%20method.md) is called the track's animation will
begin playing and the weight of the animation will increase from `0` to
the specified `weight` (defaults to `1`) over the specified `fadeTime`.

The speed the [AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) will play at is determined by the
speed parameter (defaults to `1`). When the speed is equal to `1` the
number of seconds the track will take to complete is equal to the track's
[AnimationTrack.Length](Length%20-%20property.md) property. For example, a speed of `2` will
cause the track to play twice as fast.

The weight and speed of the animation can also be changed after the
animation has begun playing by using the
[AnimationTrack:AdjustWeight()](AdjustWeight%20-%20method.md) and
[AnimationTrack:AdjustSpeed()](AdjustSpeed%20-%20method.md) methods.

If you want to start the animation at a specific point using
[AnimationTrack.TimePosition](TimePosition%20-%20property.md), it's important the animation is
played before this is done.

### Parameters

**fadeTime** — `float`

Default field: `0.100000001`.

The duration of time that the animation's weight should be faded in
for.

**weight** — `float`

Default field: `1`.

The weight the animation is to be played at.

**speed** — `float`

Default field: `1`.

The playback speed of the animation.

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
  "Animation-Speed-2",
  "Animation-TimePosition"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationTrack.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#Play) · [Exact member record](../../../Records/Members/6735d3946e90936c8a23.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
