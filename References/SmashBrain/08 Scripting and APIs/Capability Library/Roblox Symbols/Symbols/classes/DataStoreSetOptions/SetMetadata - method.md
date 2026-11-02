---
title: DataStoreSetOptions:SetMetadata — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DataStoreSetOptions/methods/DataStoreSetOptions:SetMetadata
owner: DataStoreSetOptions
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DataStoreSetOptions.yaml
source_sha256: 0f4c668b9f2fa4cfacb3ef55927819cb8aeef8200e72e30dd4ac56e06bf369c1
member_sha256: 9ea7b4787606aa95cb16f1d7b8ac222361065868f7728bf4aa939221da7f279b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreSetOptions.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DataStoreSetOptions:SetMetadata — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreSetOptions.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#datastoresetoptions) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
DataStoreSetOptions:SetMetadata(attributes: Dictionary) -> ()
```

Sets custom metadata to be associated with the key.

This function sets custom metadata used by
[GlobalDataStore:SetAsync()](../GlobalDataStore/SetAsync%20-%20method.md) to associate metadata with a key.
Metadata should be in key-value pair form.

### Parameters

**attributes** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Metadata values to set for the key.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "DataStore"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreSetOptions.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DataStoreSetOptions#SetMetadata) · [Exact member record](../../../Records/Members/095103d1d42ec09bd0f6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
