---
title: SharedTableRegistry:GetSharedTable — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SharedTableRegistry/methods/SharedTableRegistry:GetSharedTable
owner: SharedTableRegistry
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SharedTableRegistry.yaml
source_sha256: 94fda31f8a5ebc6455b18d4e8caf55f2f285fdf4ba9e831f864810ab801b1c67
member_sha256: 023df54d57b4c9a26d45457a72d56dd1e43504ca3ef99ede86e0b1aebce1a0f2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SharedTableRegistry.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SharedTableRegistry:GetSharedTable — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SharedTableRegistry.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#sharedtableregistry) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SharedTableRegistry:GetSharedTable(name: string) -> SharedTable
```

Gets the registered [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) with the specified name.

Gets the registered [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) with the specified name. If no
[SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) with that name exists, a new [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md)
is created with that name and is returned.

### Parameters

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The name of the registered [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md).

### Returns

**Result 1** — `SharedTable` — [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md)

The registered [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) with the specified name, or a
newly created and registered [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) if no
[SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) was previously registered under that name.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Safe",
  "capabilities": [
    "ScriptGlobals"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "SharedTableRegistry-GetSharedTable"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SharedTableRegistry.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SharedTableRegistry#GetSharedTable) · [Exact member record](../../../Records/Members/cb040782a35cc1186d71.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
