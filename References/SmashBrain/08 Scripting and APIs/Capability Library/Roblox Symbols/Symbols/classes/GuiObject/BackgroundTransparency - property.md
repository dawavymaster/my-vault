---
title: GuiObject.BackgroundTransparency — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GuiObject/properties/GuiObject.BackgroundTransparency
owner: GuiObject
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GuiObject.yaml
source_sha256: bb493687dabcb35792764c2fc47b825ef0920c9bcf45717fb6e25ff2028d4075
member_sha256: 08ddf6d47080147411d3139ce68b1410d5c4932b4693d4122cf83db17717fe91
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiObject.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GuiObject.BackgroundTransparency — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#guiobject) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [GuiBase2d](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase2d.md).

### Declaration

```text
GuiObject.BackgroundTransparency: float
```

Determines the transparency of the [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) background and
border.

This property determines the transparency of the [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md)
background and border. It does not, however, determine the transparency of
text if the GUI is a [TextBox](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextBox.md), [TextButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextButton.md), or
[TextLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextLabel.md); text transparency is determined
[TextBox.TextTransparency](../TextBox/TextTransparency%20-%20property.md), [TextButton.TextTransparency](../TextButton/TextTransparency%20-%20property.md), and
[TextLabel.TextTransparency](../TextLabel/TextTransparency%20-%20property.md) respectively.

If this property is set to `1`, neither the background nor the border will
render and the GUI background will be completely transparent.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiObject.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GuiObject#BackgroundTransparency) · [Exact member record](../../../Records/Members/073aaa1522ed9b302469.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
