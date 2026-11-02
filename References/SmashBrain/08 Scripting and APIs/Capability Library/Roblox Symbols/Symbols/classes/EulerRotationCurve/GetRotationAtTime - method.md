---
title: EulerRotationCurve:GetRotationAtTime — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/EulerRotationCurve/methods/EulerRotationCurve:GetRotationAtTime
owner: EulerRotationCurve
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/EulerRotationCurve.yaml
source_sha256: ab54f754e0f091c794af7b4468c2946024932a0a37358153780205250d620ed5
member_sha256: 5a8a56c237a2a894980815176a0ed4e37be5bdd34c2940f466e200c3c439d1f0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EulerRotationCurve.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# EulerRotationCurve:GetRotationAtTime — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EulerRotationCurve.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#eulerrotationcurve) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
EulerRotationCurve:GetRotationAtTime(time: float) -> CFrame
```

Samples the [EulerRotationCurve](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EulerRotationCurve.md) at a given `time` and returns the
corresponding rotation.

Samples the [EulerRotationCurve](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EulerRotationCurve.md) at a given `time` and returns the
corresponding rotation. Empty Euler angles channels are interpreted as
zero.

### Parameters

**time** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The time, in seconds, at which to sample the curve.

### Returns

**Result 1** — `CFrame` — [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md)

A [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) whose rotation is composed from the `X`, `Y`, and
`Z` Euler angles sampled at `time`, applied in the order given by
[EulerRotationCurve.RotationOrder](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EulerRotationCurve.md); empty channels are treated
as zero.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EulerRotationCurve.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/EulerRotationCurve#GetRotationAtTime) · [Exact member record](../../../Records/Members/bc3d2b4e8ea77072e13d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
