---
title: ProximityPrompt.RootLocalizationTable — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ProximityPrompt/properties/ProximityPrompt.RootLocalizationTable
owner: ProximityPrompt
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ProximityPrompt.yaml
source_sha256: 09c62ad4ba5cb22a8e8bbf23d6bc4e632a0a4221652e52d1a025788c46208fe0
member_sha256: bd0a58894d64abe1e8f1d6932f175d7c83cef298450edcb7faa000a17952b733
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPrompt.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ProximityPrompt.RootLocalizationTable — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProximityPrompt.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#proximityprompt) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ProximityPrompt.RootLocalizationTable: LocalizationTable
```

A reference to a [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) to be used to apply automated
localization to this prompt's [ProximityPrompt.ActionText](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProximityPrompt.md) and
[ProximityPrompt.ObjectText](ObjectText%20-%20property.md).

This property serves as a reference to the [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) used
to apply automated localization to the prompt's
[ProximityPrompt.ActionText](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProximityPrompt.md) and [ProximityPrompt.ObjectText](ObjectText%20-%20property.md).
In order for this to apply, [ProximityPrompt.AutoLocalize](AutoLocalize%20-%20property.md) must be
set.

Developers can set this to reference a LocalizationTable anywhere in the
[DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md). It is not required to be a child of
[LocalizationService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationService.md). If there is no translation available in the
referenced table it will look for a translation in the parent of that
table, if it is also a LocalizationTable, and so on.

**Type:** `LocalizationTable` — [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md)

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
    "UI",
    "Input"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPrompt.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt#RootLocalizationTable) · [Exact member record](../../../Records/Members/523c8b892236f31c43d2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
