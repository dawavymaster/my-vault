---
title: GuiBase2d.AbsoluteRotation — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GuiBase2d/properties/GuiBase2d.AbsoluteRotation
owner: GuiBase2d
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GuiBase2d.yaml
source_sha256: 5da436ca6688fe84c75b8858c08252049e0bff4a96f0c23b5c0bf60add711b28
member_sha256: edc62b868536ead4d04e2fab3ffb197d2c5666399c24129453bf704ad211d25a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiBase2d.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GuiBase2d.AbsoluteRotation — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase2d.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#guibase2d) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [GuiBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase.md).

### Declaration

```text
GuiBase2d.AbsoluteRotation: float
```

Describes the actual screen rotation of a [GuiBase2d](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase2d.md) element, in
degrees.

[AbsoluteRotation](AbsoluteRotation%20-%20property.md) is a read-only
property that describes the actual screen rotation of a [GuiBase2d](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase2d.md)
element, in degrees. It does **not** perform bounds checking, so its value
may not be in the range `0` to `360`.

See also [AbsolutePosition](AbsolutePosition%20-%20property.md) and
[AbsoluteSize](AbsoluteSize%20-%20property.md).

**Type:** `float`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "Unsafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiBase2d.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GuiBase2d#AbsoluteRotation) · [Exact member record](../../../Records/Members/621fd6e8f17c340e3f6b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
