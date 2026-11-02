---
title: ContentProvider:GetAssetFetchStatus — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ContentProvider/methods/ContentProvider:GetAssetFetchStatus
owner: ContentProvider
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ContentProvider.yaml
source_sha256: e01c5c828f597c51ab6053589abf6668ea3e43f455770793297e3ea44740bf25
member_sha256: 6f9979f40e48793c6c41664e9379dc0802692c58891a66c2d820b015552b6d75
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ContentProvider.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ContentProvider:GetAssetFetchStatus — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ContentProvider.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#contentprovider) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ContentProvider:GetAssetFetchStatus(contentId: ContentId) -> AssetFetchStatus
```

Gets the current [AssetFetchStatus](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AssetFetchStatus.md) of the `contentId` provided.

Gets the current [AssetFetchStatus](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AssetFetchStatus.md) of the `contentId` provided. Use
[GetAssetFetchStatusChangedSignal()](GetAssetFetchStatusChangedSignal%20-%20method.md)
to listen for changes to this value.

### Parameters

**contentId** — `ContentId`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The ID of the content to fetch the status for.

### Returns

**Result 1** — `AssetFetchStatus` — [AssetFetchStatus](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AssetFetchStatus.md)

The [AssetFetchStatus](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AssetFetchStatus.md) of the content.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "AssetManagement"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "ContentProvider-GetAssetFetchStatus1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ContentProvider.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ContentProvider#GetAssetFetchStatus) · [Exact member record](../../../Records/Members/218c754028ca86d4b879.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
