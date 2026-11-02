---
title: CompositeValueCurve:GetValueAtTime — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CompositeValueCurve/methods/CompositeValueCurve:GetValueAtTime
owner: CompositeValueCurve
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CompositeValueCurve.yaml
source_sha256: 85f3b4d70ed19c3415b5c034ef0b802c63880ac834a636a004a014e55a929af2
member_sha256: b7bea87ec1d5dc6c36bb9f883136c4e10b3192b30810c9e0b3a9938905a9ea6b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CompositeValueCurve.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CompositeValueCurve:GetValueAtTime — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CompositeValueCurve.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#compositevaluecurve) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
CompositeValueCurve:GetValueAtTime(time: float) -> Variant
```

Returns the sampled animated value at the passed `time` argument.

This method returns the sampled animated value at the passed `time`
argument. The type of the returned value will match that specified by the
[CurveType](CurveType%20-%20property.md) property.

If any child curve is missing from the children of the curve, the
corresponding value in the returned property will be `0`. For example, if
a curve has a [CurveType](CurveType%20-%20property.md) of
[CompositeValueCurveType.ColorRGB](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CompositeValueCurveType.md) but only one [FloatCurve](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FloatCurve.md)
child named `"G"`, then the returned [FloatCurve](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FloatCurve.md) will have values
of `0` for `"R"` and `"B"`, but the `"G"` value will be sampled from the
child curve.

### Parameters

**time** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Time at which to get the value.

### Returns

**Result 1** — `Variant`

The value of the curve at the passed time.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CompositeValueCurve.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CompositeValueCurve#GetValueAtTime) · [Exact member record](../../../Records/Members/c5b6dde3d78c962f29a0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
