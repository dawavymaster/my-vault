---
title: TextButton.Text — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextButton/properties/TextButton.Text
owner: TextButton
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextButton.yaml
source_sha256: 78a835bd47cfc8726c7152d603bec802a1ad1621b295647917c3a221a1088328
member_sha256: db791db9534306497c7db6a02c958efb8828d1f27a95b9df73b89a8b737fa411
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextButton.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextButton.Text — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextButton.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textbutton) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiButton.md).

### Declaration

```text
TextButton.Text: string
```

Determines the string rendered by the [TextButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextButton.md).

This property determines the text content rendered by the
[TextButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextButton.md). The visual properties of the string rendered to the
screen is determined by [TextColor3](TextColor3%20-%20property.md),
[TextTransparency](TextTransparency%20-%20property.md),
[TextSize](TextSize%20-%20property.md), [Font](Font%20-%20property.md),
[TextScaled](TextScaled%20-%20property.md),
[TextWrapped](TextWrapped%20-%20property.md),
[TextXAlignment](TextXAlignment%20-%20property.md) and
[TextYAlignment](TextYAlignment%20-%20property.md).

It is possible to render emoji such as 🔒 and other symbols which aren't
affected by the [TextColor3](TextColor3%20-%20property.md) property. These
can be pasted into [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) and [LocalScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalScript.md) objects, as well
as the field within the [Properties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/studio/properties.md)
window.

This property may contain newline characters. Similarly, this property may
contain a tab character, but it will render as a space instead.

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Fading-Banner",
  "Emoji-in-Text"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextButton.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextButton#Text) · [Exact member record](../../../Records/Members/951dcac23a33bb49e62b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
