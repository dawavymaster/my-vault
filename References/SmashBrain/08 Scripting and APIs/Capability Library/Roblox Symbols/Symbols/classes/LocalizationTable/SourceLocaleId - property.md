---
title: LocalizationTable.SourceLocaleId — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/LocalizationTable/properties/LocalizationTable.SourceLocaleId
owner: LocalizationTable
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/LocalizationTable.yaml
source_sha256: 9741b04e4211ff4f0e66f33bed85a80eb000fb56075efa9312234999c6d3be78
member_sha256: b4997f72478f906a604ac5bb74e370bfb4f50c74f063a5b1f5497e6f056e148b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationTable.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# LocalizationTable.SourceLocaleId — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#localizationtable) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
LocalizationTable.SourceLocaleId: string
```

The locale of source strings.

The Roblox locale of the input key strings for this table, for example
"en-us" or "es-es." This is typically the "development language" of the
game. For a Translator that merges multiple LocalizationTable objects,
it's the LocaleId of the Default LocalizationTable. Defaults to "en-us".

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Localization",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationTable.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/LocalizationTable#SourceLocaleId) · [Exact member record](../../../Records/Members/b17c4db181867f0d09e2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
