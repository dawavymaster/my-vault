---
title: WorldRoot:Raycast — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/WorldRoot/methods/WorldRoot:Raycast
owner: WorldRoot
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/WorldRoot.yaml
source_sha256: 6f49529f617f2c423fc5d5c71028e68d8c181f3ef31ad6fb26a6a05e7c262f2b
member_sha256: 9b643ee4ba4c558b3b8d84620efe249bf98a624d922f40d8c9d5355171855b30
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WorldRoot.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# WorldRoot:Raycast — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WorldRoot.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#worldroot) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md).

### Declaration

```text
WorldRoot:Raycast(origin: Vector3, direction: Vector3, raycastParams: RaycastParams = RaycastParams{IgnoreWater=false, BruteForceAllSlow=false, RespectCanCollide=false, CollisionGroup=Default, FilterDescendantsInstances={}}) -> RaycastResult?
```

Casts a ray using an origin, direction, and optional
[RaycastParams](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RaycastParams.md), then returns a [RaycastResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RaycastResult.md) if an
eligible object or terrain intersects the ray.

Casts a ray using an origin, direction, and optional
[RaycastParams](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RaycastParams.md). If it finds an eligible [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) or
[Terrain](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md) cell, a [RaycastResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RaycastResult.md) is returned containing
the results of the operation. If no [RaycastParams](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RaycastParams.md) object is
provided, the defaults are used (all parts are considered and
[Terrain](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md) water is not ignored).

Note that the length (magnitude) of the directional vector is important,
as objects/terrain further away than its length will not be tested. If
you're using a [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) to help create the ray components,
consider using [CFrame.LookVector](../../datatypes/CFrame/LookVector%20-%20property.md) as the directional vector and
multiply it by the desired length as shown in the example below. The
maximum length of the direction vector is 15,000 studs.

This method does **not** use a [Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md) object, but its origin and
direction components can be borrowed from [Ray.Origin](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md) and
[Ray.Direction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md).

### Parameters

**origin** — `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The origin point of the ray.

**direction** — `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The directional vector of the ray. Note that the length of this vector
matters, as parts/terrain further away than its length will not be
tested.

**raycastParams** — `RaycastParams` — [RaycastParams](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RaycastParams.md)

Default field: `"RaycastParams{IgnoreWater=false, BruteForceAllSlow=false, RespectCanCollide=false, CollisionGroup=Default, FilterDescendantsInstances={}}"`.

An object used to specify hit eligibility in the raycast operation. If
not provided, default values are used where all parts are considered
and [Terrain](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md) water is not ignored.

### Returns

**Result 1** — `RaycastResult?` — [RaycastResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RaycastResult.md)

Contains the results of a raycast operation, or `nil` if no eligible
[BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) or [Terrain](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md) cell was hit.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Safe",
  "capabilities": [],
  "simulationAccess": true
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "worldroot---raycast"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WorldRoot.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/WorldRoot#Raycast) · [Exact member record](../../../Records/Members/989b617b238c8af62e07.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
