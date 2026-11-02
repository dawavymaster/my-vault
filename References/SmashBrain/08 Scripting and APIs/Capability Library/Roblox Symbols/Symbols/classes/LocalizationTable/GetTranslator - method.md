---
title: LocalizationTable:GetTranslator — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/LocalizationTable/methods/LocalizationTable:GetTranslator
owner: LocalizationTable
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/LocalizationTable.yaml
source_sha256: 9741b04e4211ff4f0e66f33bed85a80eb000fb56075efa9312234999c6d3be78
member_sha256: 5a4e00f37ccc0a4aede016d0620b96bef8d2cd7e738f67a38f771ffb0899f4dd
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationTable.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# LocalizationTable:GetTranslator — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#localizationtable) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
LocalizationTable:GetTranslator(localeId: string) -> Instance
```

Returns a [Translator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Translator.md) for entries in this LocalizationTable, in the
specified locale.

Returns a [Translator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Translator.md) for entries in this LocalizationTable, in the
specified language. The translator will first search in this table and
then look in ancestor tables.

### Parameters

**localeId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A Roblox locale identifier (for example, "en-us" or "es-es")
specifying the language the returned Translator should target.

### Returns

**Result 1** — `Instance`

The [Translator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Translator.md) instance for the specified locale.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationTable.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/LocalizationTable#GetTranslator) · [Exact member record](../../../Records/Members/415e0b163e78df43a65b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
