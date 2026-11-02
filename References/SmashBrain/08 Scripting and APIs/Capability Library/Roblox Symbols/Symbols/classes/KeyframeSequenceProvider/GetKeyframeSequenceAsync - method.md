---
title: KeyframeSequenceProvider:GetKeyframeSequenceAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/KeyframeSequenceProvider/methods/KeyframeSequenceProvider:GetKeyframeSequenceAsync
owner: KeyframeSequenceProvider
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/KeyframeSequenceProvider.yaml
source_sha256: 23f143ae727d525d47f1488a0a1dd9b1380ff7b51cc121ff31c296d1612a7d70
member_sha256: 6291e450769443c67301800c91a60bc01910c3b0f2c0e5d0b6edb442e6d5c93a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/KeyframeSequenceProvider.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# KeyframeSequenceProvider:GetKeyframeSequenceAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeSequenceProvider.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#keyframesequenceprovider) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

**Owner deprecation notice:**

This service is deprecated and does not support the newer
[AnimationClip](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationClip.md). It's recommended to use [AnimationClipProvider](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationClipProvider.md)
instead.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
KeyframeSequenceProvider:GetKeyframeSequenceAsync(assetId: ContentId) -> Instance
```

Returns a KeyframeSequence based on the specified assetId asynchronously.

GetKeyframeSequenceAsync returns a [KeyframeSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeSequence.md) based on the
specified assetId. The assetId must correspond to an animation. The
function will yield until the [KeyframeSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeSequence.md) is loaded from the
website. Because this is a webcall it should wrapped in a pcall.

### Parameters

**assetId** — `ContentId`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The content ID of the animation.

### Returns

**Result 1** — `Instance`

The [KeyframeSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeSequence.md) found.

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "KeyframeSequenceProvider-GetKeyframeSequenceAsync1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/KeyframeSequenceProvider.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/KeyframeSequenceProvider#GetKeyframeSequenceAsync) · [Exact member record](../../../Records/Members/4f78c668e1085ceca6b3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
