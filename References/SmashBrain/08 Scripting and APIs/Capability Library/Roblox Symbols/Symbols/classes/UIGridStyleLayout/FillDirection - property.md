---
title: UIGridStyleLayout.FillDirection — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIGridStyleLayout/properties/UIGridStyleLayout.FillDirection
owner: UIGridStyleLayout
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIGridStyleLayout.yaml
source_sha256: ddbf9e453f12aeecc622b1ecb28c34f4d2db281b1e7469d7aec3eb5ba0163443
member_sha256: 7ecff8a4d102e42c39a92d87f90f0d85c9434fab3b180545e5b2e710a914a7ad
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGridStyleLayout.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIGridStyleLayout.FillDirection — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIGridStyleLayout.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uigridstylelayout) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [UILayout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UILayout.md).

### Declaration

```text
UIGridStyleLayout.FillDirection: FillDirection
```

Determines the axis in which UI objects are laid out.

The **FillDirection** property determines the axis in which UI elements
are laid out. [FillDirection.Horizontal](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FillDirection.md) arranges objects from left
to right, while [FillDirection.Vertical](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FillDirection.md) arranges objects from top to
bottom. To reverse elements, such as to arrange right to left, you'll need
to reverse the sorting; for example by negating the child UI objects'
[GuiObject.LayoutOrder](../GuiObject/LayoutOrder%20-%20property.md) values when
[UIGridStyleLayout.SortOrder](SortOrder%20-%20property.md) is set to
[SortOrder.LayoutOrder](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SortOrder.md).


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/FillDirection.png)

**Type:** `FillDirection` — [FillDirection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FillDirection.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGridStyleLayout.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIGridStyleLayout#FillDirection) · [Exact member record](../../../Records/Members/d0306a8289b7a5a57929.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
