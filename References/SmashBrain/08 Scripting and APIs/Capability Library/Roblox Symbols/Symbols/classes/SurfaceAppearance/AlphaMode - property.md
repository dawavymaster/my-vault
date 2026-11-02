---
title: SurfaceAppearance.AlphaMode — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SurfaceAppearance/properties/SurfaceAppearance.AlphaMode
owner: SurfaceAppearance
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SurfaceAppearance.yaml
source_sha256: 053467db3143e34239a1d8bca8c6dd2755eefc875d58685ffefa4bce9a796837
member_sha256: 252e47f3e769b6cd3182f263c26c02a253657f75c0c474e8197f5ab1d5d599c5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SurfaceAppearance.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SurfaceAppearance.AlphaMode — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SurfaceAppearance.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#surfaceappearance) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SurfaceAppearance.AlphaMode: AlphaMode
```

Determines how the alpha channel of the [SurfaceAppearance.ColorMap](ColorMap%20-%20property.md)
is used.

This property determines how the alpha channel of the
[SurfaceAppearance.ColorMap](ColorMap%20-%20property.md) is used.

When set to [Transparency](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AlphaMode.md) and the
[MeshPart.Transparency](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) is set to `0`, opaque pixels in the
[ColorMap](ColorMap%20-%20property.md) will render as completely
opaque in the 3D scene. This combination works better with depth-based
effects and occlusion.

When set to [Transparency](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AlphaMode.md) and the
[MeshPart.Transparency](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) is set to at least `0.02`, a different
blending method is used that can better represent smooth transparency
gradients and soft edges. This combination does not support all effects
and occlusion may not be perfect.

See [here](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/art/modeling/surface-appearance.md) for
more information.

**Type:** `AlphaMode` — [AlphaMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AlphaMode.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SurfaceAppearance.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance#AlphaMode) · [Exact member record](../../../Records/Members/a03179c7fc847a1e5fed.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
