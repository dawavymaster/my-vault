---
title: AnimationClipProvider:GetClipEvaluatorAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AnimationClipProvider/methods/AnimationClipProvider:GetClipEvaluatorAsync
owner: AnimationClipProvider
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AnimationClipProvider.yaml
source_sha256: 18ba037269e714a7518f393b54b4d539361951076ace77987f3277d9ee391430
member_sha256: b9334a0762a1caee343f11fb5746ae0833ff5d49ec67de9255cf287aa1ad97d4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationClipProvider.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AnimationClipProvider:GetClipEvaluatorAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationClipProvider.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#animationclipprovider) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AnimationClipProvider:GetClipEvaluatorAsync(assetId: ContentId) -> ClipEvaluator
```

Returns a `ClipEvaluator` for the [AnimationClip](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationClip.md) at the given
content ID, loaded asynchronously.

Fetches the [AnimationClip](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationClip.md) at the specified `assetId` and returns a
`ClipEvaluator` that wraps it. A `ClipEvaluator` samples the clip at an
arbitrary time to produce an animation pose, so you can read animation
data directly instead of playing it back through an [Animator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animator.md).

The `assetId` must be an animation asset on Roblox. Yields until the clip
is loaded and should be wrapped in a `pcall`. Loads through the same path
as
[GetAnimationClipAsync](GetAnimationClipAsync%20-%20method.md),
at the local player animation priority.

### Parameters

**assetId** — `ContentId`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The content ID of the animation to load.

### Returns

**Result 1** — `ClipEvaluator`

A `ClipEvaluator` that can sample the loaded [AnimationClip](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationClip.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Animation"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationClipProvider.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AnimationClipProvider#GetClipEvaluatorAsync) · [Exact member record](../../../Records/Members/313fecd9f87af45aac06.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
