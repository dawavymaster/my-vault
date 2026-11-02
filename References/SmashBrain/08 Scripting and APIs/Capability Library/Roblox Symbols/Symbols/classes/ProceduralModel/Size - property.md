---
title: ProceduralModel.Size — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ProceduralModel/properties/ProceduralModel.Size
owner: ProceduralModel
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ProceduralModel.yaml
source_sha256: 6adc3c89e3e483c92b269c57144e8e6afd6924f349671d1e892bcd405b7233f1
member_sha256: 59e49431d02d5db3bdfc0960555059c6e18c29b60601eaa086c2861ef5c33828
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProceduralModel.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ProceduralModel.Size — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProceduralModel.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#proceduralmodel) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md).

### Declaration

```text
ProceduralModel.Size: Vector3
```

Defines the bounding volume used for generation.

The `Size` of a `ProceduralModel` defines the bounding volume used for
generation.

In a standard model, size is a derived output value based on its contents
and can be queried using [GetBoundingBox()](../Model/GetBoundingBox%20-%20method.md).
A procedural model inverts this relationship: `Size` is an **input** that
determines how generation occurs, and is explicitly set as a property.

The `Size` property represents the **physical** dimensions of the
`ProceduralModel` and is affected by [ScaleTo](../Model/ScaleTo%20-%20method.md). The
`OnGenerate` function in a generator module doesn't need to account for
position or scaling: it produces a result of the specified `Size` around
the origin at a scale of 1, and the procedural model system automatically
uses [PivotTo()](../PVInstance/PivotTo%20-%20method.md) and
[ScaleTo()](../Model/ScaleTo%20-%20method.md) to place and scale the output in the
`ProceduralModel`.

**Type:** `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Transform",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProceduralModel.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ProceduralModel#Size) · [Exact member record](../../../Records/Members/4793d6367b83074d831f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
