---
title: FloatCurveKey.new — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/FloatCurveKey/constructors/FloatCurveKey.new
owner: FloatCurveKey
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/FloatCurveKey.yaml
source_sha256: 1a599859f632c49a9c5e1d42eb922e06435ccea2e23bc104496ac952588d4981
member_sha256: 840385d10442628092f1a1caae5098d89118ff71408ec219f7d76b0586f85e80
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/FloatCurveKey.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# FloatCurveKey.new — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/FloatCurveKey.md) · [Owner symbol route](../../../Routes/Datatypes.md#floatcurvekey) · [Symbol home](../../../INDEX.md)

### Declaration

```text
FloatCurveKey.new(time: number, value: number, Interpolation: KeyInterpolationMode)
```

Returns a new [FloatCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/FloatCurveKey.md) from the given time and value.

Creates a new [FloatCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/FloatCurveKey.md) at a given time and value.
[LeftTangent](LeftTangent%20-%20property.md) and
[RightTangent](RightTangent%20-%20property.md) are left uninitialized
and, if not initialized, tangent values of 0 will be used when evaluating
the curve.

### Parameters

**time** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Time at which to create the new [FloatCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/FloatCurveKey.md).

**value** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Value of the new [FloatCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/FloatCurveKey.md).

**Interpolation** — `KeyInterpolationMode` — [KeyInterpolationMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyInterpolationMode.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The interpolation mode for the curve segment starting at this key.
Defaults to [Cubic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyInterpolationMode.md) when omitted.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/FloatCurveKey.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/FloatCurveKey#new) · [Exact member record](../../../Records/Members/1f2fcb785adb154fcdfe.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
