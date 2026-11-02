---
title: TextFilterTranslatedResult.SourceText — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextFilterTranslatedResult/properties/TextFilterTranslatedResult.SourceText
owner: TextFilterTranslatedResult
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextFilterTranslatedResult.yaml
source_sha256: fc429e5462baabc2b5854a046c979553531d9ebb68ff3aa33c2b8d003e0b2ffd
member_sha256: d7010662fe9956424e78be88f7a2e9cda8c21e4128b43b43042ba845f177a80c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextFilterTranslatedResult.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextFilterTranslatedResult.SourceText — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextFilterTranslatedResult.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textfiltertranslatedresult) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TextFilterTranslatedResult.SourceText: TextFilterResult
```

The filtered form of the original, untranslated text.

A [TextFilterResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextFilterResult.md) representing the filtered form of the original
text that was submitted to
[TextService:FilterAndTranslateStringAsync()](../TextService/FilterAndTranslateStringAsync%20-%20method.md), in its
[TextFilterTranslatedResult.SourceLanguage](SourceLanguage%20-%20property.md). Use the returned
[TextFilterResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextFilterResult.md) to obtain the correctly filtered string for each
recipient before displaying the untranslated text. This property is
read-only.

**Type:** `TextFilterResult` — [TextFilterResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextFilterResult.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextFilterTranslatedResult.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextFilterTranslatedResult#SourceText) · [Exact member record](../../../Records/Members/ed5f359621edde081ba3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
