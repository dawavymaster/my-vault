---
title: TextFilterTranslatedResult:GetTranslations — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextFilterTranslatedResult/methods/TextFilterTranslatedResult:GetTranslations
owner: TextFilterTranslatedResult
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextFilterTranslatedResult.yaml
source_sha256: fc429e5462baabc2b5854a046c979553531d9ebb68ff3aa33c2b8d003e0b2ffd
member_sha256: f2a4ae0bc9fbbbf330ae76fa1b105d33a3035ae536d239eaccd2d2627190a2a0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextFilterTranslatedResult.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextFilterTranslatedResult:GetTranslations — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextFilterTranslatedResult.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textfiltertranslatedresult) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TextFilterTranslatedResult:GetTranslations() -> Dictionary
```

Returns all filtered translations of the source text, keyed by language.

Returns a dictionary that maps each translation's language string to its
filtered [TextFilterResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextFilterResult.md). The keys are the languages that the
source text was translated into for the requested target locales; use
[TextFilterTranslatedResult:GetTranslationForLocale()](GetTranslationForLocale%20-%20method.md) to look up a
single locale directly.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Dictionary`

A dictionary mapping each translation's language string to its
filtered [TextFilterResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextFilterResult.md).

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextFilterTranslatedResult.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextFilterTranslatedResult#GetTranslations) · [Exact member record](../../../Records/Members/d50b6b3b928de685de19.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
