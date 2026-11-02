---
title: GuiObject.SelectionImageObject — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GuiObject/properties/GuiObject.SelectionImageObject
owner: GuiObject
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GuiObject.yaml
source_sha256: bb493687dabcb35792764c2fc47b825ef0920c9bcf45717fb6e25ff2028d4075
member_sha256: d5470b1d4f5c5db1c791c375693f2e520352fcb0b2a5cd40d3cc9abb99cb1830
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiObject.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GuiObject.SelectionImageObject — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#guiobject) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [GuiBase2d](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase2d.md).

### Declaration

```text
GuiObject.SelectionImageObject: GuiObject
```

Overrides the default selection adornment used for gamepads.

This property overrides the default selection adornment used for gamepads.

Note that the chosen
[SelectionImageObject](SelectionImageObject%20-%20property.md) overlays the
selected [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) with the [Size](Size%20-%20property.md) of the
image. For best results, you should size the custom `SelectionImageObject`
via the scale [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md) values to help ensure that the object
scales properly over the selected element.

Changing the [SelectionImageObject](SelectionImageObject%20-%20property.md)
for a [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) element only affects that element. To affect all
of a user's GUI elements, set the [PlayerGui.SelectionImageObject](../PlayerGui/SelectionImageObject%20-%20property.md)
property.

To determine or set which GUI element is selected by the user, you can use
the [GuiService.SelectedObject](../GuiService/SelectedObject%20-%20property.md) property. The player uses the
gamepad to select different GUI elements, invoking the
[NextSelectionUp](NextSelectionUp%20-%20property.md),
[NextSelectionDown](NextSelectionDown%20-%20property.md),
[NextSelectionLeft](NextSelectionLeft%20-%20property.md), and
[NextSelectionRight](NextSelectionRight%20-%20property.md) events.

**Type:** `GuiObject` — [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiObject.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GuiObject#SelectionImageObject) · [Exact member record](../../../Records/Members/912f22db6c9f245c53cb.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
