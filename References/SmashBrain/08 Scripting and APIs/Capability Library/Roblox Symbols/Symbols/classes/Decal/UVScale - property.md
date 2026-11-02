---
title: Decal.UVScale — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Decal/properties/Decal.UVScale
owner: Decal
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Decal.yaml
source_sha256: 5a931ba7e9613256f6422df3e36e6de5643f7a13ac3312fa6a70a84b32c0f3aa
member_sha256: 7b409dc04d60e75ead5322c4e7f6c88dbdad74848e9e17c498a108773b1c98be
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Decal.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Decal.UVScale — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Decal.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#decal) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [FaceInstance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FaceInstance.md).

### Declaration

```text
Decal.UVScale: Vector2
```

Stretches or compresses the UV coordinates by multiplying a scale factor.

This property controls the scale applied to the horizontal and vertical
coordinates. The [X](../../datatypes/Vector2/X%20-%20property.md) value (**U**&nbsp;scale) and
[Y](../../datatypes/Vector2/Y%20-%20property.md) value (**V**&nbsp;scale) are multiplied by every
corresponding UV coordinate during texture mapping.

**Type:** `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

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
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Decal.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Decal#UVScale) · [Exact member record](../../../Records/Members/492a855873aff4eae0a7.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
