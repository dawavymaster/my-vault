---
title: LocalizationTable:SetEntryKey — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/LocalizationTable/methods/LocalizationTable:SetEntryKey
owner: LocalizationTable
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/LocalizationTable.yaml
source_sha256: 9741b04e4211ff4f0e66f33bed85a80eb000fb56075efa9312234999c6d3be78
member_sha256: 1f9b4b8e53101803ced8aa1345dd75fb8bac80583aea57420fd3318d5c600a44
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationTable.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# LocalizationTable:SetEntryKey — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#localizationtable) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
LocalizationTable:SetEntryKey(key: string, source: string, context: string, newKey: string) -> ()
```

Sets the **Key** field of a LocalizationTable entry to `newKey`, using the
specified `key`, `source`, and `context` to narrow down the entry that
will have this change applied.

Sets the **Key** field of a LocalizationTable entry to `newKey`, using the
specified `key`, `source`, and `context` to narrow down the entry that
will have this change applied.

The entry is identified by the (`key`, `source`, `context`) triple (see
[LocalizationTable:RemoveEntry()](RemoveEntry%20-%20method.md) for lookup rules). If no matching
entry exists, a new entry is created with `newKey`, the provided `source`,
and `context`. The method throws an error if `newKey` would conflict with
an existing entry's key, because keys must be unique within the table. If
`newKey` equals the entry's current key the call is a no-op.

The **Key** field is an optional unique identifier for fast hash lookups
via [Translator:FormatByKey()](../Translator/FormatByKey%20-%20method.md). When non-empty it must be unique
across the entire table.

### Parameters

**key** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The current unique key of the entry. If non-empty, identifies the
entry by itself.

**source** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The source text of the entry. Used with context to identify the entry
when key is empty.

**context** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Instance:GetFullName()](../Instance/GetFullName%20-%20method.md) path of the entry. Used with source
to identify the entry when key is empty.

**newKey** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The new key string to assign to the entry. Must be unique within the
table if non-empty.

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
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationTable.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/LocalizationTable#SetEntryKey) · [Exact member record](../../../Records/Members/d67f6d36e23ecdc9afec.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
