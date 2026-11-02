---
title: AnimationClipProvider:GetAnimationClipById — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AnimationClipProvider/methods/AnimationClipProvider:GetAnimationClipById
owner: AnimationClipProvider
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AnimationClipProvider.yaml
source_sha256: 18ba037269e714a7518f393b54b4d539361951076ace77987f3277d9ee391430
member_sha256: 79e36d3e25e28745dfc0016e0a3c65fa393950b4b24203ad463c8a6c9a5ba1ed
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationClipProvider.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AnimationClipProvider:GetAnimationClipById — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationClipProvider.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#animationclipprovider) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AnimationClipProvider:GetAnimationClipById(assetId: int64, useCache: boolean) -> AnimationClip
```

Returns a [AnimationClip](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationClip.md) from the supplied assetId.

Returns a [AnimationClip](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationClip.md) from the supplied assetId. Can optionally
cache to reduce unnecessary loading freezes.

### Deprecation notice

This function is deprecated and can lead to the game freezing until the
animation is loaded. Developers are recommended to use
`GetAnimationClipAsync` instead.

### Parameters

**assetId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The content ID of the animation.

**useCache** — `boolean`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

True if a cached version can be returned.

### Returns

**Result 1** — `AnimationClip` — [AnimationClip](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationClip.md)

The [AnimationClip](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationClip.md) found.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Animation"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationClipProvider.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AnimationClipProvider#GetAnimationClipById) · [Exact member record](../../../Records/Members/c8fc0399cc88d75d5e69.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
