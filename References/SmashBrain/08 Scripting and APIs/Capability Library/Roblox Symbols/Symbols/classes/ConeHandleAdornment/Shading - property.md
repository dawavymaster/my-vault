---
title: ConeHandleAdornment.Shading — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ConeHandleAdornment/properties/ConeHandleAdornment.Shading
owner: ConeHandleAdornment
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ConeHandleAdornment.yaml
source_sha256: 11143a528ba79f221f77d3b92bcff7171714672dd830510019d99a58edf2a748
member_sha256: 45036ff6bbfcb59ac29f98eeb398a442c397ccebda112485d7667a9099d82e83
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ConeHandleAdornment.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ConeHandleAdornment.Shading — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ConeHandleAdornment.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#conehandleadornment) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [HandleAdornment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HandleAdornment.md).

### Declaration

```text
ConeHandleAdornment.Shading: AdornShading
```

Determines how the cone adornment is shaded and whether it draws through
geometry that would otherwise occlude it.

Selects the material and render pass used to draw the cone via
[AdornShading](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md). Defaults to [Default](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md), which draws
the cone unlit and occluded by scene geometry.

[Shaded](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md) and [XRayShaded](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md) light the
cone with the scene's lighting. [XRay](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md) and
[XRayShaded](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md) draw through occluding geometry.
[AlwaysOnTop](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md) draws on top of everything with no depth
testing.

The legacy [HandleAdornment.AlwaysOnTop](../HandleAdornment/AlwaysOnTop%20-%20property.md) property only applies while
`Shading` is [Default](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md); any other value controls the
render pass on its own.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ConeHandleAdornment.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ConeHandleAdornment#Shading) · [Exact member record](../../../Records/Members/cd5f004e4e3f100ada8b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
