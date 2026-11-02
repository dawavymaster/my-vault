---
title: Model:MoveTo — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Model/methods/Model:MoveTo
owner: Model
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Model.yaml
source_sha256: 6ea8ce0636606aae5a5e8f11f0f746d5d2f9e5fce3c932fce63469f8ce601dee
member_sha256: 497e2d7b6fe6c2df21fa0d111a124bd4be2497959264a87374beca51038c041c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Model.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Model:MoveTo — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#model) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [PVInstance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PVInstance.md).

### Declaration

```text
Model:MoveTo(position: Vector3) -> ()
```

Moves the [PrimaryPart](PrimaryPart%20-%20property.md) to the given position. If
a primary part has not been specified, the root part of the model will be
used.

Moves the [PrimaryPart](PrimaryPart%20-%20property.md) to the given position. If
a primary part has not been specified, the root part of the model will be
used, but the root part is not deterministic and it is recommended that
you always set a primary part when using [MoveTo()](MoveTo%20-%20method.md).

If there are any obstructions where the model is to be moved, such as
[Terrain](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md) or other [BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md), the model will be
moved vertically upward until there is nothing in the way. If this
behavior is not desired, [PVInstance:PivotTo()](../PVInstance/PivotTo%20-%20method.md) should be used
instead.

Note that rotation is not preserved when moving a model with
[MoveTo()](MoveTo%20-%20method.md). It is recommended to use either
[TranslateBy()](TranslateBy%20-%20method.md) or [PVInstance:PivotTo()](../PVInstance/PivotTo%20-%20method.md)
if the current rotation of the model needs to be preserved.

### Parameters

**position** — `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) the [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md) is moved to.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Model-MoveTo"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Model.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Model#MoveTo) · [Exact member record](../../../Records/Members/c16fc1a495193f939f7d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
