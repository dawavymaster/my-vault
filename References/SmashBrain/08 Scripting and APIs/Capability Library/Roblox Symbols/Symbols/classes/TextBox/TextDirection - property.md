---
title: TextBox.TextDirection — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextBox/properties/TextBox.TextDirection
owner: TextBox
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextBox.yaml
source_sha256: e6397a7a79a5c19b410e14132381523c7414d30522977899c982816ad457e842
member_sha256: 8ffb09d2582eb5502189611d3422452c2c333ceffe39fb8d728f1b8d94507e2c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextBox.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextBox.TextDirection — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextBox.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textbox) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md).

### Declaration

```text
TextBox.TextDirection: TextDirection
```

Direction in which the text is rendered.

[TextDirection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TextDirection.md) in which the [TextBox](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextBox.md) renders its text.
Defaults to [TextDirection.Auto](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TextDirection.md), which picks direction from the text
content so right-to-left scripts render right-to-left.
[TextDirection.LeftToRight](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TextDirection.md) and [TextDirection.RightToLeft](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TextDirection.md)
force left-to-right or right-to-left rendering.

Supports [styling](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/ui/styling/index.md).

**Type:** `TextDirection` — [TextDirection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TextDirection.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextBox.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextBox#TextDirection) · [Exact member record](../../../Records/Members/29e84cb24c258c09aeb0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
