---
title: UIGradient.Transparency — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIGradient/properties/UIGradient.Transparency
owner: UIGradient
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIGradient.yaml
source_sha256: 2565dcc0332e28e383d4ed988ecb8dc394d519478c134e9f88252347266d9d31
member_sha256: 85497c5e06ed8ec6e337da59449fc1f471440af8d83c8d1aebba7273820a5eb6
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGradient.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIGradient.Transparency — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIGradient.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uigradient) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIComponent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIComponent.md).

### Declaration

```text
UIGradient.Transparency: NumberSequence
```

Determines how much the parent [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) can be seen through along
the length of the gradient.

This property describes how opaque the parent UI element will be along the
provided [NumberSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/NumberSequence.md). This property works in a similar
manner to [Beam.Transparency](../Beam/Transparency%20-%20property.md) or [Trail.Transparency](../Trail/Transparency%20-%20property.md), except
that it applies over a distance determined by the
[Offset](Offset%20-%20property.md) and [Rotation](Rotation%20-%20property.md).

Note that the envelope values of the
[NumberSequenceKeypoints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/NumberSequenceKeypoint.md) are ignored.

**Type:** `NumberSequence` — [NumberSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/NumberSequence.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGradient.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIGradient#Transparency) · [Exact member record](../../../Records/Members/fac921bc4c06609563b9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
