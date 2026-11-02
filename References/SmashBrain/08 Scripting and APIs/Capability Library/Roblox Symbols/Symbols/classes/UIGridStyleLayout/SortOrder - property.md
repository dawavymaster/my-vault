---
title: UIGridStyleLayout.SortOrder — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIGridStyleLayout/properties/UIGridStyleLayout.SortOrder
owner: UIGridStyleLayout
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIGridStyleLayout.yaml
source_sha256: ddbf9e453f12aeecc622b1ecb28c34f4d2db281b1e7469d7aec3eb5ba0163443
member_sha256: 92c0395f86bcdf1f6ac5252ff73902791135d861e2edba9c2cd269c2d618d0b2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGridStyleLayout.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIGridStyleLayout.SortOrder — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIGridStyleLayout.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uigridstylelayout) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [UILayout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UILayout.md).

### Declaration

```text
UIGridStyleLayout.SortOrder: SortOrder
```

Determines the order in which child UI objects are placed in a layout.

The **SortOrder** property determines the order in which child UI objects
are placed in a layout.

For [SortOrder.LayoutOrder](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SortOrder.md), an ascending sort is used on the
[LayoutOrder](../GuiObject/LayoutOrder%20-%20property.md) property of child UI objects. If
two children share the same [LayoutOrder](../GuiObject/LayoutOrder%20-%20property.md),
whichever was added sooner to the parent object takes precedence.

For [SortOrder.Name](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SortOrder.md), an alphanumeric sort is used on the
[Instance.Name](../Instance/Name%20-%20property.md) of the child UI objects.


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/SortOrder.png)

**Type:** `SortOrder` — [SortOrder](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SortOrder.md)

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
  "category": "Behavior",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGridStyleLayout.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIGridStyleLayout#SortOrder) · [Exact member record](../../../Records/Members/0dbfc86dc3f1a9eb4eea.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
