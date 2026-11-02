---
title: GeometryService:SubtractAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GeometryService/methods/GeometryService:SubtractAsync
owner: GeometryService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GeometryService.yaml
source_sha256: 716defe01b4825672cb75a0c0726184292832abee706f3ced39ccd342dcc96d6
member_sha256: ac0c77ac4d5e40ea8240691115e08406dd5098f4cd0d6741cb67b5a63416cfda
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GeometryService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GeometryService:SubtractAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GeometryService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#geometryservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GeometryService:SubtractAsync(part: Instance, parts: Array, options: Dictionary = nil) -> Array
```

Creates one or more [PartOperations](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PartOperation.md) or
[MeshParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) from one part minus the space occupied by other
parts.

Creates one or more [PartOperations](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PartOperation.md) or
[MeshParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) consisting of the space occupied by one part
minus the space occupied by the other parts. Primitive [Parts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Part.md),
[PartOperations](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PartOperation.md), and [MeshParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) are
supported as inputs, but not [Terrain](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md).

Similarly to [Clone()](../Instance/Clone%20-%20method.md), the returned parts have no
set [Parent](../Instance/Parent%20-%20property.md). In most cases, you should parent the
results to the same place as the main part, then
[Destroy()](../Instance/Destroy%20-%20method.md) the original parts.

This function replaces [BasePart:SubtractAsync()](../BasePart/SubtractAsync%20-%20method.md). Go to that page
for a description of the differences.

For more information and detailed examples, see
https://create.roblox.com/docs/parts/solid-modeling#in-experience-solid-modeling.

### Parameters

**part** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Main [Part](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Part.md), [PartOperation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PartOperation.md), or [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) to
operate on.

**parts** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Array of parts to subtract from the main part.

**options** — `Dictionary`

Default field: `"nil"`.

Options table containing all the controls for the method:

- `CollisionFidelity` — The value of
  [CollisionFidelity](../TriangleMeshPart/CollisionFidelity%20-%20property.md) in the
  resulting parts.
- `RenderFidelity` — The value of
  [RenderFidelity](../PartOperation/RenderFidelity%20-%20property.md) or
  [RenderFidelity](../MeshPart/RenderFidelity%20-%20property.md) in the resulting
  parts.
- `FluidFidelity` — The value of
  [FluidFidelity](../TriangleMeshPart/FluidFidelity%20-%20property.md) in the
  resulting parts.
- `SplitApart` — Boolean controlling whether the objects should all be
  kept together or properly split apart. Default is `true` (split).

### Returns

**Result 1** — `Array`

One or more [PartOperations](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PartOperation.md) or
[MeshParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md). If the input contained any
[MeshParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md), then the results will always be
[MeshParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "CSG"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "GeometryService-SubtractAsync"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GeometryService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GeometryService#SubtractAsync) · [Exact member record](../../../Records/Members/04b4d657d2e8322a8988.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
