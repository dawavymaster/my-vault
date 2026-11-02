---
title: TextButton.TextYAlignment — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextButton/properties/TextButton.TextYAlignment
owner: TextButton
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextButton.yaml
source_sha256: 78a835bd47cfc8726c7152d603bec802a1ad1621b295647917c3a221a1088328
member_sha256: 99483646cc08c459c653ffd9d9e9c76001375773fba8643731a7e041c8468098
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextButton.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextButton.TextYAlignment — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextButton.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textbutton) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiButton.md).

### Declaration

```text
TextButton.TextYAlignment: TextYAlignment
```

Determines the vertical alignment of rendered text.

This property determines the vertical alignment of text rendered within
the object's space. It is used in conjunction with
[TextXAlignment](TextXAlignment%20-%20property.md) to fully determine text
alignment on both axes.

Note that this property won't affect the read-only properties
[TextBounds](TextBounds%20-%20property.md) and
[TextFits](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextButton.md).

**Type:** `TextYAlignment` — [TextYAlignment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TextYAlignment.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextButton.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextButton#TextYAlignment) · [Exact member record](../../../Records/Members/4177956f704d31f98a34.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
