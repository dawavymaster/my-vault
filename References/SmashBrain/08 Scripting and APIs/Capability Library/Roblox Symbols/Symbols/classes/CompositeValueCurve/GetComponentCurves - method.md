---
title: CompositeValueCurve:GetComponentCurves — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CompositeValueCurve/methods/CompositeValueCurve:GetComponentCurves
owner: CompositeValueCurve
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CompositeValueCurve.yaml
source_sha256: 85f3b4d70ed19c3415b5c034ef0b802c63880ac834a636a004a014e55a929af2
member_sha256: a45946644a2027d25e9488847875cf00ea98c8fbfe8ca7caa15350b127f32ed5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CompositeValueCurve.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CompositeValueCurve:GetComponentCurves — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CompositeValueCurve.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#compositevaluecurve) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
CompositeValueCurve:GetComponentCurves() -> List<FloatCurve>
```

Returns the child curves with the given names for the
[CurveType](CurveType%20-%20property.md) of this
[CompositeValueCurve](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CompositeValueCurve.md).

This method returns the child curves with the given names for the
[CurveType](CurveType%20-%20property.md) of this
[CompositeValueCurve](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CompositeValueCurve.md), in the order given by the list of child
curves outlined at the top of this page. Any curve that does not exist
prior to calling this method will be created and added as a child with the
appropriate name. That new curve will be an empty [FloatCurve](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FloatCurve.md).

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `List<FloatCurve>` — [FloatCurve](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FloatCurve.md)

An array of the child [FloatCurve](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FloatCurve.md) instances that drive the
components of the animated value, in the order listed at the top of
this page. Any expected child curve that does not yet exist is created
as an empty [FloatCurve](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FloatCurve.md) and included in the result.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CompositeValueCurve.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CompositeValueCurve#GetComponentCurves) · [Exact member record](../../../Records/Members/2c342139832c8cedda28.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
