---
title: Path2D.ZIndex — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Path2D/properties/Path2D.ZIndex
owner: Path2D
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Path2D.yaml
source_sha256: b0394274e6fb7bae16d29896d4ce5d75e7a44bd101f62aa5263e0a74a1764e49
member_sha256: 8a22398ed284424a4027dd09a707772cac42a7a05127b08c160c99278961bc15
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Path2D.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Path2D.ZIndex — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path2D.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#path2d) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase.md).

### Declaration

```text
Path2D.ZIndex: int
```

Determines the order in which a [Path2D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path2D.md) path renders relative to
other GUIs.

Determines the order in which a [Path2D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path2D.md) path renders relative to
other GUIs. Works the same as [GuiObject.ZIndex](../GuiObject/ZIndex%20-%20property.md) but does not
interact with layout order in any way.

**Type:** `int`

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Path2D.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Path2D#ZIndex) · [Exact member record](../../../Records/Members/bfe87d647661471e76b9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
