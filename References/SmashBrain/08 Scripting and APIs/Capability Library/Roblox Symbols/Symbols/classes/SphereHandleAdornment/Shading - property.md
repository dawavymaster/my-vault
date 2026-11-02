---
title: SphereHandleAdornment.Shading — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SphereHandleAdornment/properties/SphereHandleAdornment.Shading
owner: SphereHandleAdornment
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SphereHandleAdornment.yaml
source_sha256: 9cdb1a8248069a77acf7ecc02f1774d0127c37b18fac0582880eaa777e0ac4c6
member_sha256: e53bba4ed1649fe8c13966e2a459de4f433eefa80bb24c1ffaa1293561a32479
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SphereHandleAdornment.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SphereHandleAdornment.Shading — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SphereHandleAdornment.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#spherehandleadornment) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [HandleAdornment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HandleAdornment.md).

### Declaration

```text
SphereHandleAdornment.Shading: AdornShading
```

Determines how the sphere adornment is shaded and whether it draws through
geometry that would otherwise occlude it.

`Shading` selects the material and render pass used to draw the sphere,
via [AdornShading](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md). It defaults to [AdornShading.Default](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md), which
draws the sphere unlit and occluded by scene geometry like an ordinary
world object.

[AdornShading.Shaded](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md) and [AdornShading.XRayShaded](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md) light the
sphere with the scene's lighting instead of drawing it unlit, while
[AdornShading.XRay](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md) and [AdornShading.XRayShaded](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md) draw the
sphere through geometry that would otherwise occlude it.
[AdornShading.AlwaysOnTop](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md) draws the sphere on top of everything else
with no depth testing.

The legacy [HandleAdornment.AlwaysOnTop](../HandleAdornment/AlwaysOnTop%20-%20property.md) property only takes effect
while `Shading` is [AdornShading.Default](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdornShading.md); any other `Shading` value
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SphereHandleAdornment.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SphereHandleAdornment#Shading) · [Exact member record](../../../Records/Members/84c2f908601cdce7a248.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
