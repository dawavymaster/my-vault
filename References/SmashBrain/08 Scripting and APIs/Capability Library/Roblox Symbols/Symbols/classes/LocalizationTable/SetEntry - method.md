---
title: LocalizationTable:SetEntry — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/LocalizationTable/methods/LocalizationTable:SetEntry
owner: LocalizationTable
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/LocalizationTable.yaml
source_sha256: 9741b04e4211ff4f0e66f33bed85a80eb000fb56075efa9312234999c6d3be78
member_sha256: 590f4d6f3679ace418036bfd24a765001b2dbd9c4e3974308eb9a4d3c2a89616
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationTable.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# LocalizationTable:SetEntry — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#localizationtable) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
LocalizationTable:SetEntry(key: string, targetLocaleId: string, text: string) -> ()
```

Sets the translation `text` for the `targetLocaleId` locale on the entry
identified by `key`, creating the entry if it doesn't exist.

Deprecated. Prefer [LocalizationTable:SetEntryValue()](SetEntryValue%20-%20method.md) for matching
an entry by key, source, and context, or
[LocalizationTable:SetEntries()](SetEntries%20-%20method.md) to set many entries at once. Sets
the translation `text` for the locale `targetLocaleId` on the
[LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) entry identified by `key`, creating a new entry
with an empty source and context if no entry with that key exists. When
`targetLocaleId` matches the table's
[LocalizationTable.SourceLocaleId](SourceLocaleId%20-%20property.md), the entry's **Source** field is
also set to `text`.

### Deprecation notice

This item has been superseded by [LocalizationTable:SetEntries()](SetEntries%20-%20method.md)
which should be used in all new work.

### Parameters

**key** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The unique key identifying the entry. If no entry with this key
exists, a new entry is created.

**targetLocaleId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The Roblox locale identifier (for example, "en-us" or "fr-fr") for the
translation to set.

**text** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The translation text to store for the specified locale.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationTable.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/LocalizationTable#SetEntry) · [Exact member record](../../../Records/Members/2e388ecca8257e976f3d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
