---
title: EulerRotationCurve:GetAnglesAtTime — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/EulerRotationCurve/methods/EulerRotationCurve:GetAnglesAtTime
owner: EulerRotationCurve
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/EulerRotationCurve.yaml
source_sha256: ab54f754e0f091c794af7b4468c2946024932a0a37358153780205250d620ed5
member_sha256: a2a1d6a481fb6cb41dc4b0fabed7ecc3855acedcc870e55a9c6584f074c2465d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EulerRotationCurve.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# EulerRotationCurve:GetAnglesAtTime — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EulerRotationCurve.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#eulerrotationcurve) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
EulerRotationCurve:GetAnglesAtTime(time: float) -> Array
```

Samples the three [FloatCurves](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FloatCurve.md) (`X`, `Y`, `Z`) at the
passed `time` argument and returns the result as three Euler angles.

Samples the three [FloatCurves](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FloatCurve.md) (`X`, `Y`, `Z`) at the
passed `time` argument and returns the result as three Euler angles. If a
channel curve is missing or no key is found in the curve, the channel is
evaluated as `nil`.

### Parameters

**time** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The time, in seconds, at which to sample the three channel curves.

### Returns

**Result 1** — `Array`

An array of three values holding the sampled `X`, `Y`, and `Z` Euler
angles; any channel whose curve is missing or has no key at `time` is
returned as `nil`.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EulerRotationCurve.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/EulerRotationCurve#GetAnglesAtTime) · [Exact member record](../../../Records/Members/57c4ff79c6a699a16c17.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
