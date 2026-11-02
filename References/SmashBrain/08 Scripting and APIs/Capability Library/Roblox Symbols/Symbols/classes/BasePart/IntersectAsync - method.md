---
title: BasePart:IntersectAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BasePart/methods/BasePart:IntersectAsync
owner: BasePart
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BasePart.yaml
source_sha256: f5d0f480c5d10d86fd1a197ce1594cc54e5f6308679975e1a28235704c4f4e1e
member_sha256: a833ba58fbc2c34fd48c05247cd796782d7341d106d164aebaf8b90fa1c33c12
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BasePart.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BasePart:IntersectAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#basepart) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [PVInstance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PVInstance.md).

### Declaration

```text
BasePart:IntersectAsync(parts: Instances, collisionfidelity: CollisionFidelity = Default, renderFidelity: RenderFidelity = Automatic) -> Instance
```

Creates a new [IntersectOperation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IntersectOperation.md) from the overlapping geometry of
the part and the other parts in the given array.

Creates a new [IntersectOperation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IntersectOperation.md) from the intersecting geometry of
the part and the other parts in the given array. Only [Parts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Part.md)
are supported, not [Terrain](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md) or [MeshParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md). Similar
to [Clone()](../Instance/Clone%20-%20method.md), the returned object has no set
[Parent](../Instance/Parent%20-%20property.md).

The following properties from the calling part are applied to the
resulting [IntersectOperation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IntersectOperation.md):

- [Color](Color%20-%20property.md), [Material](Material%20-%20property.md),
  [MaterialVariant](MaterialVariant%20-%20property.md),
  [Reflectance](Reflectance%20-%20property.md),
  [Transparency](Transparency%20-%20property.md)
- [CanCollide](CanCollide%20-%20property.md)
- [Anchored](Anchored%20-%20property.md), [Density](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md),
  [Elasticity](Elasticity%20-%20property.md),
  [ElasticityWeight](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md),
  [Friction](Friction%20-%20property.md),
  [FrictionWeight](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md)

#### Migration

It is highly recommended to use the newer
[GeometryService:IntersectAsync()](../GeometryService/IntersectAsync%20-%20method.md) instead of this method. As well
as having better performance and more features, the new method differs as
follows:

- The output is an array of instances rather than a single instance.
- The input parts do not need to be parented to the scene, allowing for
  background operations.
- When the `SplitApart` option is set to `true` (default), each distinct
  body will be returned in its own [PartOperation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PartOperation.md).
- All the returned parts are in the coordinate space of the main part, so
  their [PVInstance.Origin](../PVInstance/Origin%20-%20property.md) positions are the same as the main
  part's. This keeps the vertices of the mesh in the same position
  relative to the object as before the operation, but it does also mean
  the `(0, 0, 0)` of a returned part is not necessarily at the center of
  its body.

#### Notes

- The original parts remain intact following a successful intersect
  operation. In most cases, you should [Destroy()](../Instance/Destroy%20-%20method.md)
  all of the original parts and parent the returned
  [IntersectOperation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IntersectOperation.md) to the same place as the calling
  [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md).
- By default, the face colors of the resulting intersection are borrowed
  from the [Color](Color%20-%20property.md) property of the original parts. To
  change the entire intersection to a specific color, set its
  [UsePartColor](../PartOperation/UsePartColor%20-%20property.md) property to `true`.
- If an intersect operation would result in a part with more than 20,000
  triangles, it will be simplified to 20,000 triangles.

### Parameters

**parts** — `Instances`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The objects taking part in the intersection.

**collisionfidelity** — `CollisionFidelity` — [CollisionFidelity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CollisionFidelity.md)

Default field: `"Default"`.

The [CollisionFidelity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CollisionFidelity.md) value for the resulting
[IntersectOperation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IntersectOperation.md).

**renderFidelity** — `RenderFidelity` — [RenderFidelity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RenderFidelity.md)

Default field: `"Automatic"`.

The [RenderFidelity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RenderFidelity.md) value of the resulting
[PartOperation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PartOperation.md).

### Returns

**Result 1** — `Instance`

Resulting [IntersectOperation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IntersectOperation.md) with default name **Intersect**.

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

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BasePart.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BasePart#IntersectAsync) · [Exact member record](../../../Records/Members/c71f70cabec76c13c0d0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
