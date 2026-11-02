---
title: PathfindingService:FindPathAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PathfindingService/methods/PathfindingService:FindPathAsync
owner: PathfindingService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PathfindingService.yaml
source_sha256: 04354dfc9b854189540733bda58ca08760e487f82a74de280d9352178ff12be9
member_sha256: 290afd1084bdfce62e8ae9330f7ef49250bb7ee525c8de534bdf34f7ef339a62
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PathfindingService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PathfindingService:FindPathAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PathfindingService.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#pathfindingservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PathfindingService:FindPathAsync(start: Vector3, finish: Vector3) -> Path
```

Finds a [Path](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path.md) between the two provided points.

This function is used to find a [Path](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path.md) between two provided points.
This path uses the navigation grid created by [PathfindingService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PathfindingService.md)
and makes sure that the path can be followed by a regular-sized Roblox
character.

This function returns a [Path](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path.md) object which contains the coordinates
of the path. If no path is found between the two points, this function
will still return a [Path](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path.md) object, but that object's
[Path.Status](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path.md) will be [PathStatus.NoPath](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PathStatus.md).

To get the waypoints of a [Path](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path.md) object, you can use the
[Path:GetWaypoints()](../Path/GetWaypoints%20-%20method.md) function.

### Deprecation notice

This function has been superseded by the sequential method of calling
[PathfindingService:CreatePath()](CreatePath%20-%20method.md) followed by
[Path](../Path/ComputeAsync%20-%20method.md). This lets you create a [Path](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path.md)
object using various custom parameters and then compute or re-compute a
path on the same object if any dynamic changes within the place block the
path.

### Parameters

**start** — `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Path start coordinates.

**finish** — `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Path finish coordinates.

### Returns

**Result 1** — `Path` — [Path](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path.md)

A [Path](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path.md) object.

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
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PathfindingService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PathfindingService#FindPathAsync) · [Exact member record](../../../Records/Members/c38b2f8620c0a5667bb6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
