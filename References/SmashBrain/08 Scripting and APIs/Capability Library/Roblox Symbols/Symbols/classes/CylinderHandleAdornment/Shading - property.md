---
title: CylinderHandleAdornment.Shading — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CylinderHandleAdornment/properties/CylinderHandleAdornment.Shading
owner: CylinderHandleAdornment
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CylinderHandleAdornment.yaml
source_sha256: c7611ab768a10342660b7f7a00d5807d9d5724c0662cfa62f476b2e99adba5b7
member_sha256: 0535345c5f1b3ef6bda89d5dc334fb289c8e7cda54a6cbda9b9456c435fdf595
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CylinderHandleAdornment.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CylinderHandleAdornment.Shading — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CylinderHandleAdornment.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#cylinderhandleadornment) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [HandleAdornment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HandleAdornment.md).

### Declaration

```text
CylinderHandleAdornment.Shading: AdornShading
```

Determines how the cylinder adornment is shaded and whether it draws
through geometry that would otherwise occlude it.

`Shading` selects the material and render pass used to draw the cylinder,
using a value of the [AdornShading](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md) enum. It defaults to
[Default](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md), which draws the cylinder unlit and occluded
by scene geometry like an ordinary world object.

[Shaded](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md) and [XRayShaded](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md) light the
cylinder with the scene's lighting instead of drawing it unlit, while
[XRay](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md) and [XRayShaded](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md) draw the
cylinder through geometry that would otherwise occlude it.
[AlwaysOnTop](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md) draws the cylinder on top of everything
else with no depth testing.

The legacy [HandleAdornment.AlwaysOnTop](../HandleAdornment/AlwaysOnTop%20-%20property.md) property only takes effect
while `Shading` is [Default](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md); any other `Shading` value
determines the render pass on its own.

**Type:** `AdornShading` — [AdornShading](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CylinderHandleAdornment.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CylinderHandleAdornment#Shading) · [Exact member record](../../../Records/Members/7241445c43ce8d01e1f7.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
