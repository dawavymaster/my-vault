---
title: Animator:GetPlayingAnimationTracks — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Animator/methods/Animator:GetPlayingAnimationTracks
owner: Animator
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Animator.yaml
source_sha256: 50007c07a12924dde194fcb57afdf95db1fab19d414b32b1e4c14338dfe6e46b
member_sha256: df3ffece9af988c5e3e239851b1110fcdce8049507d03ac66d3a1c7f9325df8e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Animator.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Animator:GetPlayingAnimationTracks — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animator.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#animator) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Animator:GetPlayingAnimationTracks() -> Array
```

Returns the list of currently active
[AnimationTracks](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md).

Returns the list of currently active
[AnimationTracks](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) on this [Animator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animator.md). This
includes tracks that are fading out and does **not** depend on
[AnimationTrack.IsPlaying](../AnimationTrack/IsPlaying%20-%20property.md) being `true`; as a result,
[GetTrackByAnimationId()](GetTrackByAnimationId%20-%20method.md) may be a
better option to get a specific [AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) by its asset ID.
Fading tracks are automatically stopped and removed from this list once
their blend weight reaches zero.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Array`

An array of currently active [AnimationTracks](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) on
this [Animator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animator.md), including tracks that are fading out.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Animation"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Animator.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Animator#GetPlayingAnimationTracks) · [Exact member record](../../../Records/Members/c96dac3799b732877fb2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
