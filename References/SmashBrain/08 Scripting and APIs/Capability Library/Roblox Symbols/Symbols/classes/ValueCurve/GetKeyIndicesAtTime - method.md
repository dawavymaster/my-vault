---
title: ValueCurve:GetKeyIndicesAtTime — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ValueCurve/methods/ValueCurve:GetKeyIndicesAtTime
owner: ValueCurve
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ValueCurve.yaml
source_sha256: e55d88483d95d3d9af92172c5c6fec3beb73271e57f286bce15bce1974b4253b
member_sha256: 3dcb8923fec00e62e6c04f5e899e3e6a39428554867f77e42bb5338d79c02b19
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ValueCurve.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ValueCurve:GetKeyIndicesAtTime — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ValueCurve.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#valuecurve) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ValueCurve:GetKeyIndicesAtTime(time: float) -> Array
```

Returns the index of the last and first key of a period of time.

The first item in the returned array is the index of the last key with
time less than or equal to `time` (or the lesser of either `1` or the
curve length if no key was found). The second item in the returned array
is the index of the first key with time greater than or equal to `time`
(or the curve length if no key was found satisfying the inequality).

### Parameters

**time** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A time during the animation. Inputs will be clamped between `0` and
the time of the last key held by this [ValueCurve](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ValueCurve.md).

### Returns

**Result 1** — `Array`

An array of two indices bracketing `time`: the index of the last key
at or before `time`, and the index of the first key at or after
`time`.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ValueCurve.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ValueCurve#GetKeyIndicesAtTime) · [Exact member record](../../../Records/Members/0bb1c6215d68aae4f091.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
