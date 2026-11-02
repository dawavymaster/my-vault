---
title: ValueCurve:InsertKeyValue — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ValueCurve/methods/ValueCurve:InsertKeyValue
owner: ValueCurve
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ValueCurve.yaml
source_sha256: e55d88483d95d3d9af92172c5c6fec3beb73271e57f286bce15bce1974b4253b
member_sha256: 3f475bc58bf7e97511cad7c4f73211287263213a674d28dd1282f8800c25a38a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ValueCurve.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ValueCurve:InsertKeyValue — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ValueCurve.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#valuecurve) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ValueCurve:InsertKeyValue(time: float, value: Variant, Interpolation: KeyInterpolationMode) -> Array
```

Creates a key for the given value and inserts it at the given time. If a
key at the same time is found, it will be replaced.

Creates a [ValueCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md) from the given arguments and inserts it
in this curve. If a key at the same time is found, it will be replaced. In
the returned array, the first value is `true` if a key was added or
`false` if a previous key was replaced; the second value is the index at
which the marker was added.

If there are not yet any keys, then the key may be added. If keys exist,
the type of the value must match those of existing keys; otherwise a
message is printed and `{false, -1}` is returned.

### Parameters

**time** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Time at which to insert the new [ValueCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md). - type:
number

**value** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Value of the inserted [ValueCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md). - type: any

**Interpolation** — `KeyInterpolationMode` — [KeyInterpolationMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyInterpolationMode.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Interpolation mode of the inserted [ValueCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md). - type:
KeyInterpolationMode

### Returns

**Result 1** — `Array`

(see description)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ValueCurve.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ValueCurve#InsertKeyValue) · [Exact member record](../../../Records/Members/d279d236b703523d7935.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
