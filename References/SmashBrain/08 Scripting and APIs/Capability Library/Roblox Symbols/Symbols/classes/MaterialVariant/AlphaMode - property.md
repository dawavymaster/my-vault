---
title: MaterialVariant.AlphaMode — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MaterialVariant/properties/MaterialVariant.AlphaMode
owner: MaterialVariant
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MaterialVariant.yaml
source_sha256: c266db2c2517353f91e8f130a450b36eb3373fba4010dddae3be63ce4b98aae8
member_sha256: df0e96b33863875d1c746a8d97eafce37594fdd5c40d979a5f6d1567a5169a27
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MaterialVariant.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MaterialVariant.AlphaMode — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MaterialVariant.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#materialvariant) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MaterialVariant.AlphaMode: AlphaMode
```

Determines how the alpha channel of the [MaterialVariant.ColorMap](ColorMap%20-%20property.md)
is used.

This property determines how the alpha channel of the
[MaterialVariant.ColorMap](ColorMap%20-%20property.md) is used.

When set to [Transparency](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AlphaMode.md) and the
[MeshPart.Transparency](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) is set to `0`, opaque pixels in the
[ColorMap](ColorMap%20-%20property.md) renders as completely opaque in
the 3D scene. This combination works better with depth-based effects and
occlusion.

When set to [Transparency](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AlphaMode.md) and the
[MeshPart.Transparency](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) is set to at least `0.02`, a different
blending method is used that can better represent smooth transparency
gradients and soft edges. This combination does not support all effects
and occlusion may not be perfect.

For more information, see
[Alpha modes](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/art/modeling/surface-appearance.md).

**Type:** `AlphaMode` — [AlphaMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AlphaMode.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotBrowsable"
  ],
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
    "Material"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MaterialVariant.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MaterialVariant#AlphaMode) · [Exact member record](../../../Records/Members/d4852abcd994a2bf2d29.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
