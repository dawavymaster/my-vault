---
title: DataStoreOptions:SetExperimentalFeatures — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DataStoreOptions/methods/DataStoreOptions:SetExperimentalFeatures
owner: DataStoreOptions
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DataStoreOptions.yaml
source_sha256: 2ea90337172dfdc25f380b09f6c01558724269bb66fe82c4aa1b171315fd28e3
member_sha256: 4522ca2132323a32d1e83f5cf642d288f63e605acf7098b9e593381b7b7fcf8b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreOptions.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DataStoreOptions:SetExperimentalFeatures — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreOptions.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#datastoreoptions) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
DataStoreOptions:SetExperimentalFeatures(experimentalFeatures: Dictionary) -> ()
```

Currently has no observable effect on data store behavior.

Accepts a dictionary of feature-name keys mapped to boolean values and
stores them on this [DataStoreOptions](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreOptions.md) instance. Calling this method
has no observable effect on runtime behavior.

### Parameters

**experimentalFeatures** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Luau table in `key = value` format where the key is the experimental
feature name and the value is a boolean which specifies whether to
enable.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreOptions.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DataStoreOptions#SetExperimentalFeatures) · [Exact member record](../../../Records/Members/027afaf9605f290ecf5b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
