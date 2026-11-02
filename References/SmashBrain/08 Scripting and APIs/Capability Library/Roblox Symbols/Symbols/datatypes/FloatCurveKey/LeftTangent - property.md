---
title: FloatCurveKey.LeftTangent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/FloatCurveKey/properties/FloatCurveKey.LeftTangent
owner: FloatCurveKey
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/FloatCurveKey.yaml
source_sha256: 1a599859f632c49a9c5e1d42eb922e06435ccea2e23bc104496ac952588d4981
member_sha256: e9cc1a4ce750ff011d9ff7c1f0f505ba3b1ffce2dad8dcc8a76b21f90fbd8008
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/FloatCurveKey.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# FloatCurveKey.LeftTangent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/FloatCurveKey.md) · [Owner symbol route](../../../Routes/Datatypes.md#floatcurvekey) · [Symbol home](../../../INDEX.md)

### Declaration

```text
FloatCurveKey.LeftTangent: number
```

The tangent to the left of this [FloatCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/FloatCurveKey.md).

The slope of the curve arriving at this key from the previous key. The
default value is `nil`, which means the tangent is automatically computed
(an effective value of `0` is used during evaluation). Unlike
[RightTangent](RightTangent%20-%20property.md), this property can be
set on a key with any interpolation mode, because the preceding segment
may itself use cubic interpolation and therefore needs a defined left
tangent at this endpoint.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/FloatCurveKey.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/FloatCurveKey#LeftTangent) · [Exact member record](../../../Records/Members/60850ed220445515398c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
