---
title: ValueCurveKey.new — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/ValueCurveKey/constructors/ValueCurveKey.new
owner: ValueCurveKey
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/ValueCurveKey.yaml
source_sha256: 135bb06dff5980fb1c0f48affe8d3ace64b40df3f0268485f2d7410d3f9904ab
member_sha256: a900087186efbb637104f1c770bdb17b894ef7bfda71a065de8dcf7f728a6811
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/ValueCurveKey.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ValueCurveKey.new — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md) · [Owner symbol route](../../../Routes/Datatypes.md#valuecurvekey) · [Symbol home](../../../INDEX.md)

### Declaration

```text
ValueCurveKey.new(time: number, value: any, Interpolation: KeyInterpolationMode)
```

Returns a new [ValueCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md) from the given time and value.

Creates a new [ValueCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md) at a given time and value.
[LeftTangent](LeftTangent%20-%20property.md) and
[RightTangent](RightTangent%20-%20property.md) are left uninitialized
and, if not initialized, tangent values of '0' will be used when
evaluating the curve.

### Parameters

**time** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Time at which to create the new [ValueCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md).

**value** — `any`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Value of the new [ValueCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md).

**Interpolation** — `KeyInterpolationMode` — [KeyInterpolationMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyInterpolationMode.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The interpolation mode for the curve segment starting at this key.
Defaults to [KeyInterpolationMode.Constant](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyInterpolationMode.md) if omitted.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/ValueCurveKey.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/ValueCurveKey#new) · [Exact member record](../../../Records/Members/8e3c004df832652fcae2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
