---
title: WorldRoot:FindPartOnRayWithIgnoreList — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/WorldRoot/methods/WorldRoot:FindPartOnRayWithIgnoreList
owner: WorldRoot
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/WorldRoot.yaml
source_sha256: 6f49529f617f2c423fc5d5c71028e68d8c181f3ef31ad6fb26a6a05e7c262f2b
member_sha256: eac0bcd526099d056cc2acb9d3fe514a68e780b50e7dbc71d501d24982c3b113
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WorldRoot.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# WorldRoot:FindPartOnRayWithIgnoreList — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WorldRoot.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#worldroot) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md).

### Declaration

```text
WorldRoot:FindPartOnRayWithIgnoreList(ray: Ray, ignoreDescendantsTable: Instances, terrainCellsAreCubes: boolean = False, ignoreWater: boolean = False) -> Tuple
```

Returns the first [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) or [Terrain](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md) cell intersecting
with the given [Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md) that isn't in, nor is a descendant of an
object in, the given ignore list.

This function is a variant of [WorldRoot:FindPartOnRay()](FindPartOnRay%20-%20method.md) with the
addition of an ignore list. This lets you ignore certain parts or
[Models](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md).

Those looking to **include** a specific group of objects should instead
use [WorldRoot:FindPartOnRayWithWhitelist()](FindPartOnRayWithWhitelist%20-%20method.md).

### Deprecation notice

This function has been deprecated. Use [WorldRoot:Raycast()](Raycast%20-%20method.md) along
with [RaycastParams](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RaycastParams.md) for new work.

### Parameters

**ray** — `Ray` — [Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A [Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md) whose origin and direction define the raycast.

**ignoreDescendantsTable** — `Instances`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An array of objects whose descendants are excluded from the raycast.

**terrainCellsAreCubes** — `boolean`

Default field: `false`.

Whether [Terrain](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md) cells are treated as full cubes when
calculating intersection. Default is false.

**ignoreWater** — `boolean`

Default field: `false`.

Whether [Terrain](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md) water cells are ignored by the ray. Default is
false.

### Returns

**Result 1** — `Tuple`

The [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) or [Terrain](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md) cell hit, the
[Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) point of intersection, the [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)
surface normal at the point of intersection, and the [Material](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Material.md)
of the [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) or terrain cell hit.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WorldRoot.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/WorldRoot#FindPartOnRayWithIgnoreList) · [Exact member record](../../../Records/Members/b19a394d9e7f3f5b86fb.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
