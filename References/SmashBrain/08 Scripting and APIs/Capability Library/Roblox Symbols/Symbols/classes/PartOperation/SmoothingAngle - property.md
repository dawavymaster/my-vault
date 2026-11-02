---
title: PartOperation.SmoothingAngle — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PartOperation/properties/PartOperation.SmoothingAngle
owner: PartOperation
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PartOperation.yaml
source_sha256: 8a6932b2836cfde97d18c3e4d8229a33f04a7edef377532a72b3e7abeeee0165
member_sha256: 0a01c7cb00fb08dd33a6a670ca825602ce7862632abcd28bc39475b686e1e9ae
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PartOperation.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PartOperation.SmoothingAngle — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PartOperation.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#partoperation) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [TriangleMeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TriangleMeshPart.md).

### Declaration

```text
PartOperation.SmoothingAngle: float
```

An angle in degrees which affects the smooth shading of a solid modeled
part.

This property represents an angle in degrees for a threshold value between
face normals on a [solid modeled](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/parts/solid-modeling.md) part.
If the normal difference is less than the value, normals will be adjusted
to smooth the difference. While a value between 30 and 70 degrees usually
produces a good result, values between 90 and 180 are not recommended as
they may cause a "shadowing" effect on unions with sharp edges.

Note that smoothing does not affect the normals between different
materials or different colors.

**Type:** `float`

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
    "Basic",
    "CSG"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PartOperation.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PartOperation#SmoothingAngle) · [Exact member record](../../../Records/Members/2b3efb62fc3617d9ce0f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
