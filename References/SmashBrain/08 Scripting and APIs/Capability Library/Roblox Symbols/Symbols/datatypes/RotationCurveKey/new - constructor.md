---
title: RotationCurveKey.new — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/RotationCurveKey/constructors/RotationCurveKey.new
owner: RotationCurveKey
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/RotationCurveKey.yaml
source_sha256: b35ec62eeef3aec69c4e3419663093b404233c53dbe6f3e53f777135e500ceec
member_sha256: e0557af8dfd717f207755da1f75c07e2ed10ea8bbfd6b85a2b6a32207dfce7c0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RotationCurveKey.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RotationCurveKey.new — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RotationCurveKey.md) · [Owner symbol route](../../../Routes/Datatypes.md#rotationcurvekey) · [Symbol home](../../../INDEX.md)

### Declaration

```text
RotationCurveKey.new(time: number, cframe: CFrame, Interpolation: KeyInterpolationMode)
```

Returns a new [RotationCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RotationCurveKey.md) at a given time with a given
[CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md).

Creates a new [RotationCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RotationCurveKey.md) at a given time with a given
[CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md). [LeftTangent](LeftTangent%20-%20property.md) and
[RightTangent](RightTangent%20-%20property.md) are left
uninitialized and, if not initialized, tangent values of 0 will be used
when evaluating the curve.

### Parameters

**time** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Time at which to create the new [RotationCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RotationCurveKey.md).

**cframe** — `CFrame` — [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

[CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) of the new [RotationCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RotationCurveKey.md).

**Interpolation** — `KeyInterpolationMode` — [KeyInterpolationMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyInterpolationMode.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The interpolation mode for the segment started by this key. Defaults
to [KeyInterpolationMode.Cubic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyInterpolationMode.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RotationCurveKey.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/RotationCurveKey#new) · [Exact member record](../../../Records/Members/9f6c0b043961e60a5760.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
