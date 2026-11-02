---
title: LocalizationTable:SetEntrySource — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/LocalizationTable/methods/LocalizationTable:SetEntrySource
owner: LocalizationTable
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/LocalizationTable.yaml
source_sha256: 9741b04e4211ff4f0e66f33bed85a80eb000fb56075efa9312234999c6d3be78
member_sha256: 7d3034c97f36f1847cc8c1730c47b118002935fe31d002ec55339d423e07dba0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationTable.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# LocalizationTable:SetEntrySource — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#localizationtable) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
LocalizationTable:SetEntrySource(key: string, source: string, context: string, newSource: string) -> ()
```

Sets the **Source** field of a LocalizationTable entry to `newSource`,
using the specified `key`, `source`, and `context` to narrow down the
entry that will have this change applied.

Sets the **Source** field of a LocalizationTable entry to `newSource`,
using the specified `key`, `source`, and `context` to narrow down the
entry that will have this change applied.

The entry is identified by the (`key`, `source`, `context`) triple (see
[LocalizationTable:RemoveEntry()](RemoveEntry%20-%20method.md) for lookup rules). If no matching
entry exists, a new entry is created with the provided `key`, `newSource`,
and `context`. The method throws an error if the resulting (`key`,
`newSource`, `context`) combination would conflict with an existing entry.
If `newSource` equals the entry's current source the call is a no-op.

The **Source** field is the original text in the source language used by
the [LocalizationService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationService.md) automatic text replacement system to match
GUI text at runtime. Changing the source also recomputes the internal
expression matcher, so parameterized format strings (e.g. `{1:translate}`)
are re-parsed immediately.

### Parameters

**key** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The unique key of the entry. If non-empty, identifies the entry by
itself.

**source** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The current source text of the entry. Used with context to identify
the entry when key is empty.

**context** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Instance:GetFullName()](../Instance/GetFullName%20-%20method.md) path of the entry. Used with source
to identify the entry when key is empty.

**newSource** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The new source text to assign to the entry. Used by the automatic text
replacement system for matching GUI text at runtime.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationTable.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/LocalizationTable#SetEntrySource) · [Exact member record](../../../Records/Members/5cd171a1ca48f4d78a74.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
