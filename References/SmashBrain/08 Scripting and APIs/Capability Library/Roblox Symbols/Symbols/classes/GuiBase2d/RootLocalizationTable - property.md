---
title: GuiBase2d.RootLocalizationTable — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GuiBase2d/properties/GuiBase2d.RootLocalizationTable
owner: GuiBase2d
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GuiBase2d.yaml
source_sha256: 5da436ca6688fe84c75b8858c08252049e0bff4a96f0c23b5c0bf60add711b28
member_sha256: 61f5cf24dc6470f13312a027889df4aae9e83a9dc01b67e813ddb6b6a26d5e57
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiBase2d.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GuiBase2d.RootLocalizationTable — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase2d.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#guibase2d) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [GuiBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase.md).

### Declaration

```text
GuiBase2d.RootLocalizationTable: LocalizationTable
```

A reference to a [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) to be used to apply automated
localization to this [GuiBase2d](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase2d.md) and its descendants.

A reference to a [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) to be used to apply automated
localization to this [GuiBase2d](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase2d.md) and its descendants.
[AutoLocalize](AutoLocalize%20-%20property.md) must be set to `true` on the
[GuiBase2d](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase2d.md) and its ancestors for automated localization to be
applied.

You can set this to reference a [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) anywhere in the
[DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md). The [GuiBase2d](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase2d.md) object and all of its children
will try to use that specific [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) and its ancestors
for automatic text replacement before using the tables under
[LocalizationService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationService.md) in an undefined order and the cloud table.

If there is no translation available in the referenced table, it will look
for a translation in the parent of that table, if it is also a
[LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md), and so on.

See also [LocalizationService:GetTableEntries()](../LocalizationService/GetTableEntries%20-%20method.md) which explains how
the [RootLocalizationTable](RootLocalizationTable%20-%20property.md) is used
for automated localization.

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
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiBase2d.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GuiBase2d#RootLocalizationTable) · [Exact member record](../../../Records/Members/d55dd0fbb52beb2c2a93.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
