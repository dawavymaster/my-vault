---
title: GuiBase2d.Localize — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GuiBase2d/properties/GuiBase2d.Localize
owner: GuiBase2d
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GuiBase2d.yaml
source_sha256: 5da436ca6688fe84c75b8858c08252049e0bff4a96f0c23b5c0bf60add711b28
member_sha256: b55cb2b4be2e35e206dc2601585f6aa8086f7f342c87b71a3c9e6edd75b346c8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiBase2d.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GuiBase2d.Localize — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase2d.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#guibase2d) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [GuiBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase.md).

### Declaration

```text
GuiBase2d.Localize: boolean
```

Automatically set to true when a localization table's
[LocalizationTable.Root](../LocalizationTable/Root%20-%20property.md) targets this object, or an ancestor of this
object.

This property is automatically set to true when a localization table's
[LocalizationTable.Root](../LocalizationTable/Root%20-%20property.md) targets this object, or an ancestor of this
object. [LocalizationTables](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) with their
[LocalizationTable.Root](../LocalizationTable/Root%20-%20property.md) property pointed at an instance will
localize all [TextLabel.TextButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextLabel.md) that are descendants of the root
instance.

### Deprecation notice

This item is deprecated. Do not use it for new work.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Hidden",
    "NotReplicated",
    "Deprecated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Localization",
  "serialization": {
    "can_load": true,
    "can_save": false
  },
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiBase2d.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GuiBase2d#Localize) · [Exact member record](../../../Records/Members/306c3d2d37ac8b3daa1f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
