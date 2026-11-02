---
title: AnimationClipProvider:GetAnimations — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AnimationClipProvider/methods/AnimationClipProvider:GetAnimations
owner: AnimationClipProvider
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AnimationClipProvider.yaml
source_sha256: 18ba037269e714a7518f393b54b4d539361951076ace77987f3277d9ee391430
member_sha256: 220f052d9fc032e95785cd86e4e8ea34727db060faf8088ab2964e63481f8f80
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationClipProvider.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AnimationClipProvider:GetAnimations — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationClipProvider.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#animationclipprovider) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AnimationClipProvider:GetAnimations(userId: User) -> Instance
```

This function returns an [InventoryPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InventoryPages.md) object which can be used
to iterate over animations owned by a specific user.

This function returns an [InventoryPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InventoryPages.md) object which can be used
to iterate over animations owned by a specific user. It yields until the
first page of results is loaded from the website. The `userId` must be a
positive number; otherwise the call errors.

This function is deprecated. Use
[GetAnimationsAsync](GetAnimationsAsync%20-%20method.md)
instead, which behaves identically.

### Parameters

**userId** — `User` — [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The user ID of the user.

### Returns

**Result 1** — `Instance`

An [InventoryPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InventoryPages.md) of animations.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields",
    "Deprecated"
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationClipProvider.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AnimationClipProvider#GetAnimations) · [Exact member record](../../../Records/Members/e3a7c40e44e522d385f3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
