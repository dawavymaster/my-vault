---
title: ValueCurveKey.RightTangent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/ValueCurveKey/properties/ValueCurveKey.RightTangent
owner: ValueCurveKey
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/ValueCurveKey.yaml
source_sha256: 135bb06dff5980fb1c0f48affe8d3ace64b40df3f0268485f2d7410d3f9904ab
member_sha256: bd56f7c023c7cda250664a2f474b89b051fabb736a9e35373032a923ddeaedc5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/ValueCurveKey.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ValueCurveKey.RightTangent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md) · [Owner symbol route](../../../Routes/Datatypes.md#valuecurvekey) · [Symbol home](../../../INDEX.md)

### Declaration

```text
ValueCurveKey.RightTangent: number
```

The tangent to the right of this [ValueCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md).

The outgoing tangent (slope) at this key, used when the
[Interpolation](Interpolation%20-%20property.md) is
[KeyInterpolationMode.Cubic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyInterpolationMode.md). Defaults to `nil` (unset); when unset,
an effective tangent of `0` is used during curve evaluation. Attempting to
set this property on a key whose interpolation mode is not Cubic throws a
runtime error. This property is automatically cleared when
[Interpolation](Interpolation%20-%20property.md) is changed to a
non-cubic mode.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/ValueCurveKey.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/ValueCurveKey#RightTangent) · [Exact member record](../../../Records/Members/de7a66d9402c59f36108.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
