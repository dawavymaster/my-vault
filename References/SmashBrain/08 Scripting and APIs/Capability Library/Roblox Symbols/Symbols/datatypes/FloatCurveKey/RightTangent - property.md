---
title: FloatCurveKey.RightTangent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/FloatCurveKey/properties/FloatCurveKey.RightTangent
owner: FloatCurveKey
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/FloatCurveKey.yaml
source_sha256: 1a599859f632c49a9c5e1d42eb922e06435ccea2e23bc104496ac952588d4981
member_sha256: 3ce31299046d366d8521be9ab9074298dabcd7c7ad2bbc986ffd6a509add0c8e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/FloatCurveKey.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# FloatCurveKey.RightTangent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/FloatCurveKey.md) · [Owner symbol route](../../../Routes/Datatypes.md#floatcurvekey) · [Symbol home](../../../INDEX.md)

### Declaration

```text
FloatCurveKey.RightTangent: number
```

The tangent to the right of this [FloatCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/FloatCurveKey.md).

The slope of the curve leaving this key toward the next key. The default
value is `nil`, which means the tangent is automatically computed (an
effective value of `0` is used during evaluation). This property can only
be set when [Interpolation](Interpolation%20-%20property.md) is
[KeyInterpolationMode.Cubic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyInterpolationMode.md); attempting to set it on a key with
Constant or Linear interpolation raises a runtime error. Pairing a
different RightTangent value on this key with a different
[LeftTangent](LeftTangent%20-%20property.md) value on the next key
creates a discontinuity in slope (a "corner") at the next key.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/FloatCurveKey.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/FloatCurveKey#RightTangent) · [Exact member record](../../../Records/Members/90e8e0a9132bc2451d8a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
