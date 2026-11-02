---
title: TextLabel.TextDirection — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextLabel/properties/TextLabel.TextDirection
owner: TextLabel
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextLabel.yaml
source_sha256: 2591bdc586ffd70b3792fa6705e26b5a64867446d9a155fed0c4b8e78d468991
member_sha256: 9aa83c91fc2d2aa0287789d63573e99b6837ab6c16b445f8e4a9c0f9f016451e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextLabel.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextLabel.TextDirection — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextLabel.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textlabel) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiLabel.md).

### Declaration

```text
TextLabel.TextDirection: TextDirection
```

Direction in which the text is rendered.

This property sets the base direction in which the [TextLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextLabel.md)
orders and renders its text, using a value of the [TextDirection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TextDirection.md)
enum. It defaults to [TextDirection.Auto](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TextDirection.md), which infers the direction
from the content of [Text](Text%20-%20property.md) so that left-to-right and
right-to-left scripts are ordered correctly. Set it to
[TextDirection.LeftToRight](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TextDirection.md) or [TextDirection.RightToLeft](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TextDirection.md) to
force a specific direction regardless of the text content.

This property supports [styling](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/ui/styling/index.md).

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextLabel.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextLabel#TextDirection) · [Exact member record](../../../Records/Members/8fe27cef5173c8f79191.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
