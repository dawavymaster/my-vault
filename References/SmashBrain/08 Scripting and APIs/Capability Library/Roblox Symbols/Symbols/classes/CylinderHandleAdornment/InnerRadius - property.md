---
title: CylinderHandleAdornment.InnerRadius — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CylinderHandleAdornment/properties/CylinderHandleAdornment.InnerRadius
owner: CylinderHandleAdornment
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CylinderHandleAdornment.yaml
source_sha256: c7611ab768a10342660b7f7a00d5807d9d5724c0662cfa62f476b2e99adba5b7
member_sha256: 43300380a167994ec2a5f2c6813e1e27e1ef77247bf6f152859c436c33f54e1a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CylinderHandleAdornment.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CylinderHandleAdornment.InnerRadius — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CylinderHandleAdornment.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#cylinderhandleadornment) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [HandleAdornment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HandleAdornment.md).

### Declaration

```text
CylinderHandleAdornment.InnerRadius: float
```

Inner radius with which to render a hollow cylinder.

The inner radius with which to render a hollow cylinder, in studs. For
example, if [Radius](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CylinderHandleAdornment.md) is `2` and
`InnerRadius` is `1`, the adornment will be a hollow cylinder with a "wall
thickness" of 1 stud. This property can be combined with
[Angle](Angle%20-%20property.md) to render a sector of a hollow
cylinder.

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
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Basic",
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CylinderHandleAdornment.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CylinderHandleAdornment#InnerRadius) · [Exact member record](../../../Records/Members/d08e99afbfe402842671.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
