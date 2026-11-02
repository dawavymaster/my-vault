---
title: ValueCurveKey.LeftTangent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/ValueCurveKey/properties/ValueCurveKey.LeftTangent
owner: ValueCurveKey
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/ValueCurveKey.yaml
source_sha256: 135bb06dff5980fb1c0f48affe8d3ace64b40df3f0268485f2d7410d3f9904ab
member_sha256: 07cf47928d125db50ef9aab1168a414ee321b6f389cd4234c2915e64fc849b3d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/ValueCurveKey.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ValueCurveKey.LeftTangent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md) · [Owner symbol route](../../../Routes/Datatypes.md#valuecurvekey) · [Symbol home](../../../INDEX.md)

### Declaration

```text
ValueCurveKey.LeftTangent: number
```

The tangent to the left of this [ValueCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md).

The incoming tangent (slope) at this key, used when the preceding segment
uses [KeyInterpolationMode.Cubic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyInterpolationMode.md) interpolation. Defaults to `nil`
(unset); when unset, an effective tangent of `0` is used during curve
evaluation. Unlike [RightTangent](RightTangent%20-%20property.md),
this property can be set on any key regardless of its own interpolation
mode, because it defines the slope at the endpoint of the preceding cubic
segment.

**Type:** `number`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "default": null,
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/ValueCurveKey.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/ValueCurveKey#LeftTangent) · [Exact member record](../../../Records/Members/bc508d9ad6ea15d3f742.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
