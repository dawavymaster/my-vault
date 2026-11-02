---
title: IKControl:GetRawFinalTarget — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/IKControl/methods/IKControl:GetRawFinalTarget
owner: IKControl
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/IKControl.yaml
source_sha256: 8f691362d0960b58e6c1b481a13d1f419ce602e40a6695236794a3d23e06a9ab
member_sha256: ccf9addcccb807f4ddace2f00e99d5405c69032d4ed1b8ea55e2db440b76f9b3
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IKControl.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# IKControl:GetRawFinalTarget — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IKControl.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#ikcontrol) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
IKControl:GetRawFinalTarget() -> CFrame
```

Returns the world-space target [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) the solver aims for
before [SmoothTime](SmoothTime%20-%20property.md) smoothing is applied.

Returns the [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) that the solver aims the
[EndEffector](EndEffector%20-%20property.md) at on the current frame, before
[SmoothTime](SmoothTime%20-%20property.md) smoothing is applied. This is the
[Target](Target%20-%20property.md) after [Weight](Weight%20-%20property.md),
[Offset](Offset%20-%20property.md), and
[EndEffectorOffset](EndEffectorOffset%20-%20property.md) are factored in. For
a `LookAt` [Type](Type%20-%20property.md), it's the world position the chain
is oriented toward.

Compare with
[GetSmoothedFinalTarget()](GetSmoothedFinalTarget%20-%20method.md), which
returns the same target after smoothing. The two are equal when
[SmoothTime](SmoothTime%20-%20property.md) is `0`.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `CFrame` — [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md)

The final target [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md), in world space, before smoothing.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Animation"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IKControl.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/IKControl#GetRawFinalTarget) · [Exact member record](../../../Records/Members/6d27b6e33e6202637a12.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
