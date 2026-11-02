---
title: GuiButton.AutoButtonColor — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GuiButton/properties/GuiButton.AutoButtonColor
owner: GuiButton
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GuiButton.yaml
source_sha256: 1fae0c2cfe6022e3ee9481123ba03bc34f7136667f3b2a1890df7430deef89f7
member_sha256: 21d13c29c9a4396cd1d6c6d53cbac8c69707cc7b1b00f6ca015fd7348ffcb2dc
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiButton.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GuiButton.AutoButtonColor — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiButton.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#guibutton) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md).

### Declaration

```text
GuiButton.AutoButtonColor: boolean
```

Determines whether the button automatically changes color when the mouse
hovers over or clicks on it.

This property determines whether the button automatically changes color
when the user's [Mouse](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Mouse.md) hovers over or clicks on it. If `true`, the
button will automatically change color when the mouse hovers over or
clicks on it. If `false`, the button will not change.

If you would like to customize how a button changes when the user's mouse
hovers over or clicks on it, consider using an [ImageButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ImageButton.md) and
changing the element's [HoverImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ImageButton.md) and
[PressedImage](../ImageButton/PressedImage%20-%20property.md).

Please note that this property will not have an effect on an
[ImageButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ImageButton.md) if its [Image](../ImageButton/Image%20-%20property.md) property is set
to an image. Additionally, this property will not affect an
[ImageButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ImageButton.md) on mouse hover when its
[HoverImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ImageButton.md) is not `nil`, nor on mouse click
if its [PressedImage](../ImageButton/PressedImage%20-%20property.md) is not `nil`.

**Type:** `boolean`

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
  "category": "Data",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiButton.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GuiButton#AutoButtonColor) · [Exact member record](../../../Records/Members/994365d476b84c8c3550.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
