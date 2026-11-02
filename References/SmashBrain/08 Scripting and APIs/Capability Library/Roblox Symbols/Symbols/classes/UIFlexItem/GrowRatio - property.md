---
title: UIFlexItem.GrowRatio — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIFlexItem/properties/UIFlexItem.GrowRatio
owner: UIFlexItem
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIFlexItem.yaml
source_sha256: 15e7e5dd97509e524b6bfded80d9d0777613b8e625756689eb956900483dcdd6
member_sha256: 0eab49eda85072ec44ddd6f7dcac85dd57f3fdface004d93391839b601c04c32
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIFlexItem.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIFlexItem.GrowRatio — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIFlexItem.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uiflexitem) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIComponent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIComponent.md).

### Declaration

```text
UIFlexItem.GrowRatio: float
```

Determines the amount the parent [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) grows relative to other
items in the line. Applies only if [FlexMode](FlexMode%20-%20property.md) is
set to [UIFlexMode.Custom](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UIFlexMode.md).

If there is free space in the flex line, this property determines the
amount the parent [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) grows relative to other flex items in
the line. Applies only if [FlexMode](FlexMode%20-%20property.md) is set to
[UIFlexMode.Custom](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UIFlexMode.md).

**Type:** `float`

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
  "category": "Appearance",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIFlexItem.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIFlexItem#GrowRatio) · [Exact member record](../../../Records/Members/20eec53105429b5a2726.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
