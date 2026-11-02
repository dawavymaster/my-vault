---
title: RotationCurve:GetKeyIndicesAtTime — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RotationCurve/methods/RotationCurve:GetKeyIndicesAtTime
owner: RotationCurve
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RotationCurve.yaml
source_sha256: 0d59ff6f4b6073b6455bbe73bceee9d154585ad63f6339ff0abe1f119687ab59
member_sha256: 0421682c44c0b9304f9b13f90928d0c8ad345ac6f6a1200028c444b1a133fd78
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RotationCurve.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RotationCurve:GetKeyIndicesAtTime — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RotationCurve.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#rotationcurve) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RotationCurve:GetKeyIndicesAtTime(time: float) -> Array
```

Returns the index of the last and first key of a period of time.

The first item in the returned array is the index of the last key with
time less than or equal to `time` (or the lesser of either 1 or the curve
length if no key was found). The second item in the returned array is the
index of the first key with time greater than or equal to `time` (or the
curve length if no key was found satisfying the inequality).

### Parameters

**time** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Time to look up within the curve.

### Returns

**Result 1** — `Array`

Array with the indices of the keys that bracket `time`.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RotationCurve.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RotationCurve#GetKeyIndicesAtTime) · [Exact member record](../../../Records/Members/f3543efc797a15ced480.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
