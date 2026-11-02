---
title: TextFilterTranslatedResult:GetTranslationForLocale — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextFilterTranslatedResult/methods/TextFilterTranslatedResult:GetTranslationForLocale
owner: TextFilterTranslatedResult
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextFilterTranslatedResult.yaml
source_sha256: fc429e5462baabc2b5854a046c979553531d9ebb68ff3aa33c2b8d003e0b2ffd
member_sha256: 1a397fc41bbd728cd532746414357b0e6bac114a22da683e4327bb63a2b873d4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextFilterTranslatedResult.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextFilterTranslatedResult:GetTranslationForLocale — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextFilterTranslatedResult.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textfiltertranslatedresult) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TextFilterTranslatedResult:GetTranslationForLocale(locale: string) -> TextFilterResult
```

Returns the filtered translation of the source text for the given locale.

Returns the filtered [TextFilterResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextFilterResult.md) for the translation of the
source text into `locale`, or `nil` if the result contains no translation
for that locale. The `locale` argument is normalized to its language
before lookup, so locale variants that share a language resolve to the
same translation.

### Parameters

**locale** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The locale identifier of the translation to retrieve.

### Returns

**Result 1** — `TextFilterResult` — [TextFilterResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextFilterResult.md)

The filtered [TextFilterResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextFilterResult.md) for the requested locale, or
`nil` if the result contains no translation for it.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextFilterTranslatedResult.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextFilterTranslatedResult#GetTranslationForLocale) · [Exact member record](../../../Records/Members/cabde1ad09cb3516585c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
