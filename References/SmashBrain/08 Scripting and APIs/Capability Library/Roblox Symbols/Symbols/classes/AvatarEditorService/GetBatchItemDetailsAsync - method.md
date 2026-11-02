---
title: AvatarEditorService:GetBatchItemDetailsAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AvatarEditorService/methods/AvatarEditorService:GetBatchItemDetailsAsync
owner: AvatarEditorService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AvatarEditorService.yaml
source_sha256: 16c9a7d3db295aee1822953bee2d5d516a2cb42e7c6e65e697c0fdbd72913064
member_sha256: cc0f6e11c6b3a9bd64425d9d90b1dfa366292ac11ac75cc8c3669b478517a894
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AvatarEditorService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AvatarEditorService:GetBatchItemDetailsAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AvatarEditorService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#avatareditorservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AvatarEditorService:GetBatchItemDetailsAsync(itemIds: Array, itemType: AvatarItemType) -> Array
```

Gets the item details for a list of items at once.

Gets the item details for a list of items at once. More efficient than
[AvatarEditorService:GetItemDetailsAsync()](GetItemDetailsAsync%20-%20method.md) if you need to get the
item details for multiple items.

Returns an array of items (see Item Details Response above in summary).
Each item includes the `TimedOptions` field when the asset supports timed
ownership.

### Parameters

**itemIds** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The list of item ids to get details of.

**itemType** — `AvatarItemType` — [AvatarItemType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AvatarItemType.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The type of the item ids provided.

### Returns

**Result 1** — `Array`

Returns an array of item details.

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
    "AssetRead"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AvatarEditorService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AvatarEditorService#GetBatchItemDetailsAsync) · [Exact member record](../../../Records/Members/8e4c4f8684bdbb2cac8d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
