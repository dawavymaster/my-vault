---
title: Translator:FormatByKey — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Translator/methods/Translator:FormatByKey
owner: Translator
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Translator.yaml
source_sha256: a34e0cdd1d3f9413399fc792a0d90b8db94f7951f608dbe357a7c72f411815b4
member_sha256: b7d84264ebfbbaf3518a47c710bce41c096ac051accb92549bab749112c63ecc
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Translator.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Translator:FormatByKey — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Translator.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#translator) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Translator:FormatByKey(key: string, args: Variant) -> string
```

Returns the localized text string in a [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) based on
its [Translator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Translator.md) locale, by key.

Returns the localized text string in a [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) based on
its [Translator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Translator.md) locale, by key. The optional **args** table is used
for filling format parameters in the matching text entry.

Note that this method will throw an error in the following cases:

- If none of the [LocalizationTables](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) available to
  this [Translator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Translator.md) include a value for the given key.
- If the
  [format string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/localization/translate-dynamic-content.md)
  for the key uses numbered parameters and **args** is not an array.
- If the
  [format string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/localization/translate-dynamic-content.md)
  uses named parameters and **args** is not a table of key-value pairs.
- If **args** is missing values for parameters that are used in the
  matching
  [format string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/localization/translate-dynamic-content.md).

See
[Localize with scripting](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/localization/localize-with-scripting.md)
for more details and usage examples of this function.

### Parameters

**key** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The **Key** value to look up and translate.

**args** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

To be provided if the **Source** text and translations contain format
strings. Will be a Luau table of values **or** key-value pairs,
depending on whether the format strings are numbered or named.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

The localized text string associated with the given **key**, with any
format parameters filled in from **args**.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Translator.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Translator#FormatByKey) · [Exact member record](../../../Records/Members/fdc70bd721def3be2a86.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
