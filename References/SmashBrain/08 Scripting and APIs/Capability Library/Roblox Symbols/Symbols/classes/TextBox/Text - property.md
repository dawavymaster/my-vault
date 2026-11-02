---
title: TextBox.Text — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextBox/properties/TextBox.Text
owner: TextBox
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextBox.yaml
source_sha256: e6397a7a79a5c19b410e14132381523c7414d30522977899c982816ad457e842
member_sha256: 3039c14e06d94ef7722da5062985a8ae693dfc231bde09d32a6e0583d448266c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextBox.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextBox.Text — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextBox.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textbox) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md).

### Declaration

```text
TextBox.Text: string
```

Determines the string rendered by the `TextBox` element.

This property determines the text content rendered by the `TextBox`
element. The visual properties of the string rendered to the screen is
determined by [TextColor3](TextColor3%20-%20property.md),
[TextTransparency](TextTransparency%20-%20property.md),
[TextSize](TextSize%20-%20property.md), [FontFace](FontFace%20-%20property.md), and
other properties.

It is possible to render emoji such as 👋 and other symbols. These special
symbols aren't affected by the [TextColor3](TextColor3%20-%20property.md)
property.

This property may contain newline characters, but it is not possible to
type newline characters within the **Properties** window. Similarly, this
property may contain a tab character, but it will render as a space
instead.

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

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
  "category": "Text",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextBox.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextBox#Text) · [Exact member record](../../../Records/Members/b2864450eeb366f3229f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
