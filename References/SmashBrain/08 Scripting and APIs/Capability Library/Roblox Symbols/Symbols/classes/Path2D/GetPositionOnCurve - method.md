---
title: Path2D:GetPositionOnCurve — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Path2D/methods/Path2D:GetPositionOnCurve
owner: Path2D
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Path2D.yaml
source_sha256: b0394274e6fb7bae16d29896d4ce5d75e7a44bd101f62aa5263e0a74a1764e49
member_sha256: 2c37a307423ee845159dc34204ad246b5e418b4178737485fa93e665d8a8e45a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Path2D.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Path2D:GetPositionOnCurve — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path2D.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#path2d) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase.md).

### Declaration

```text
Path2D:GetPositionOnCurve(t: float) -> UDim2
```

Returns the position at a given value in parameter space.

Returns the 2D [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md) position at a given `t` value between `0`
and `1` (inclusive), representing the parameter space result of querying
the spline. The values will be more tightly packed near bends and wider
apart in straighter segments; see
[GetPositionOnCurveArcLength()](GetPositionOnCurveArcLength%20-%20method.md)
for even spacing results.

Throws an error if the [Path2D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path2D.md) has less than two control points.

### Parameters

**t** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The value to query the [Path2D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path2D.md) at.

### Returns

**Result 1** — `UDim2` — [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md)

The position in parameter space.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Path2D.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Path2D#GetPositionOnCurve) · [Exact member record](../../../Records/Members/638dafdcc29d82e94a1c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
