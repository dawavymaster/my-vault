---
title: File:GetTemporaryId — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/File/methods/File:GetTemporaryId
owner: File
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/File.yaml
source_sha256: fd17c3dbe26977586c7cb8ba627b1bcf949664c1b37836029dece0cc9bc0ed8d
member_sha256: 1061d7281f36895b690804de0fdbefb299cdb233f932a7d47e2a1eb9f7eb42f0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/File.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# File:GetTemporaryId — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/File.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#file) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
File:GetTemporaryId() -> ContentId
```

Gets a `rbxtemp://` asset ID for this [File](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/File.md).

This function is used to retrieve a temporary asset ID associated with the
[File](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/File.md). The ID can be used like `rbxassetid://`, for example it can
be assigned to the [Image](../ImageLabel/Image%20-%20property.md) property of an
[ImageLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ImageLabel.md).

Throws an error if the file does not exist on disk.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `ContentId`

The temporary asset ID.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": [
    "AssetRead"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/File.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/File#GetTemporaryId) · [Exact member record](../../../Records/Members/eb0315a63c7138796659.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
