---
title: Animator:GetTrackByAnimationId — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Animator/methods/Animator:GetTrackByAnimationId
owner: Animator
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Animator.yaml
source_sha256: 50007c07a12924dde194fcb57afdf95db1fab19d414b32b1e4c14338dfe6e46b
member_sha256: ba79a45bfb4abbdae579f0959fcdccff6b30057c44c069b61057ab93c1e9cdca
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Animator.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Animator:GetTrackByAnimationId — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animator.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#animator) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Animator:GetTrackByAnimationId(animationId: ContentId) -> AnimationTrack?
```

Returns an existing [AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) on this [Animator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animator.md) that
was loaded from an [Animation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animation.md) with the given animation ID. Unlike
[LoadAnimation()](LoadAnimation%20-%20method.md), this method does not
create a new [AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) instance.

Returns an existing [AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) on this [Animator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animator.md) that
was loaded from an [Animation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animation.md) with the given animation ID. Unlike
[LoadAnimation()](LoadAnimation%20-%20method.md), this method does **not**
create a new [AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) instance; it only looks up a track
that was previously loaded.

If multiple tracks have been loaded for the same animation ID, this method
returns the first match. If no matching track exists, it returns `nil`.

### Parameters

**animationId** — `ContentId`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The asset ID of the [Animation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animation.md) whose loaded track should be
retrieved.

### Returns

**Result 1** — `AnimationTrack?` — [AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md)

The first [AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) on this `Animator` that was loaded
from the given animation ID, or `nil` if none has been loaded.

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Animator-GetTrackByAnimationId"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Animator.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Animator#GetTrackByAnimationId) · [Exact member record](../../../Records/Members/47e2e4243a9c6c710cfa.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
