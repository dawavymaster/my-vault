---
title: LocalizationService:GetTranslatorForLocaleAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/LocalizationService/methods/LocalizationService:GetTranslatorForLocaleAsync
owner: LocalizationService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/LocalizationService.yaml
source_sha256: 0a6345bbac7dce888699c811feb34741540be53b826de61a8ea23ed10b18bc49
member_sha256: f533f84d1f6f56e37eabc29ed227cd0e190c51f9c548192c64b5ccf7dbecb5c4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# LocalizationService:GetTranslatorForLocaleAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#localizationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
LocalizationService:GetTranslatorForLocaleAsync(locale: string) -> Instance
```

Yields until the cloud [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) for the argument locale
has been loaded - if available. Returns a [Translator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Translator.md) instance to
be used for translations for the provided locale.

This function takes a locale code as an argument and yields until the
cloud [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) for that locale has been loaded, if
available. It then returns a [Translator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Translator.md) object which can be used
to perform translations for that locale if any are available. The entries
used for localization are the entries provided by the
[LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) hierarchy under [LocalizationService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationService.md) as
well as the cloud table (if available). This will be the same set of
entries returned by [LocalizationService:GetTableEntries(nil)](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationService.md).

This function can error and thus should be wrapped in a `pcall()`.

See also:

- [LocalizationService:GetTranslatorForPlayer()](GetTranslatorForPlayer%20-%20method.md) gets the translator
  corresponding to the locale of the provided player. This function is
  deprecated and should not be used in new work.
- [LocalizationService:GetTranslatorForPlayerAsync()](GetTranslatorForPlayerAsync%20-%20method.md) yields until
  the cloud [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) for the locale of the provided
  player has loaded and then gets the translator corresponding to the
  locale of the provided player.

### Parameters

**locale** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A Roblox supported language or locale code.

### Returns

**Result 1** — `Instance`

The [Translator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Translator.md) instance for the specified locale.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "getting-and-using-a-translator-for-a-locale"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/LocalizationService#GetTranslatorForLocaleAsync) · [Exact member record](../../../Records/Members/6b53c51fbd7bcba1a30e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
