---
title: DataStoreIncrementOptions:SetMetadata — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DataStoreIncrementOptions/methods/DataStoreIncrementOptions:SetMetadata
owner: DataStoreIncrementOptions
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DataStoreIncrementOptions.yaml
source_sha256: 0c342a22bb07bfa5dc3a946fc39a344ea70fadefec8a9a25d9dce82bc5730e80
member_sha256: f38083eb5280be17f20a0c9f266a7a5fc584f6abe0609feb3b1a602ea48207f2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreIncrementOptions.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DataStoreIncrementOptions:SetMetadata — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreIncrementOptions.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#datastoreincrementoptions) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
DataStoreIncrementOptions:SetMetadata(attributes: Dictionary) -> ()
```

Sets custom metadata to be associated with the key.

This function sets custom metadata used by
[GlobalDataStore:IncrementAsync()](../GlobalDataStore/IncrementAsync%20-%20method.md) to associate metadata with a key.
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreIncrementOptions.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DataStoreIncrementOptions#SetMetadata) · [Exact member record](../../../Records/Members/6550528ef21264dba500.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
