---
title: TextLabel.Font — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextLabel/properties/TextLabel.Font
owner: TextLabel
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextLabel.yaml
source_sha256: 2591bdc586ffd70b3792fa6705e26b5a64867446d9a155fed0c4b8e78d468991
member_sha256: f36b6043e9fcc041dd92a76c95a3f989fde029a609b4c216eb23c5d4d29ec914
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextLabel.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextLabel.Font — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextLabel.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textlabel) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiLabel.md).

### Declaration

```text
TextLabel.Font: Enum.Font
```

Determines the font used to render text.

This property selects one of several pre-defined fonts with which the
[TextLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextLabel.md) will render its text. Some fonts have bold, italic
and/or light variants.

With the exception of the [Font.Legacy](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Font.md) font, each font will render
text with the line height equal to the [TextSize](TextSize%20-%20property.md)
property.

The [Font.Code](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Font.md) font is the only monospace font. It has the unique
property that each character has the exact same width and height ratio of
1:2, where the width of each character is approximately half the
[TextSize](TextSize%20-%20property.md) property.

This property is kept in sync with the [FontFace](FontFace%20-%20property.md)
property.

**Type:** `Enum.Font` — [Enum](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Enum.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Hidden",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Text",
  "serialization": {
    "can_load": true,
    "can_save": false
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
  "Show-All-Fonts",
  "Cycle-Font"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextLabel.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextLabel#Font) · [Exact member record](../../../Records/Members/54940dbeb1827220c21a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
