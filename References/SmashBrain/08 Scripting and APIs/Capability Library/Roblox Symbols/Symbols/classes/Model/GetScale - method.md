---
title: Model:GetScale — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Model/methods/Model:GetScale
owner: Model
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Model.yaml
source_sha256: 6ea8ce0636606aae5a5e8f11f0f746d5d2f9e5fce3c932fce63469f8ce601dee
member_sha256: 0fa3d0655d54232e73bdf9ea3991dee5166dcf69104007a681171263c7a4efdb
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Model.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Model:GetScale — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#model) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [PVInstance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PVInstance.md).

### Declaration

```text
Model:GetScale() -> float
```

Returns the canonical scale of the model, which defaults to 1 for newly
created models and will change as it is scaled via
[Model:ScaleTo()](ScaleTo%20-%20method.md).

Models contain a persistent canonical scale factor, which starts out at 1
for newly created models and changes as the model is scaled by calling
[Model:ScaleTo()](ScaleTo%20-%20method.md). This function returns the current canonical scale
factor of the model.

The current scale factor does not _directly_ impact the size of Instances
under the model. It is used for content authoring and scripting purposes
to remember how the model has been scaled relative to its original size.

Within a given session, the model will cache the precise original size
information of the descendant Instances after the first
[Model:ScaleTo()](ScaleTo%20-%20method.md) call. This means that calling
[ScaleTo(x)](ScaleTo%20-%20method.md) followed by
[ScaleTo(1)](ScaleTo%20-%20method.md) will get you back _exactly_ the
original configuration of the model with no floating point drift. Avoiding
floating point drift is the motivation for having a Scale**To** function
instead of a Scale**By** function.

The scale factor does impact engine behavior in one way: The scale factor
of a model will be applied to joint offsets of
[Animations](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animation.md) played on an [AnimationController](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationController.md)
under that model, so that animated rigs will correctly play back
animations even when scaled.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `float`

The current canonical scale factor of the model.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [],
  "simulationAccess": true
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Model-Substitute-Using-GetScale"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Model.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Model#GetScale) · [Exact member record](../../../Records/Members/a8218738977c3d049e49.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
