---
title: Path:GetWaypoints — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Path/methods/Path:GetWaypoints
owner: Path
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Path.yaml
source_sha256: 9d860b74df3312f41bb44e8fa6f30feeb7796f9146a0a1ac830ba1ce0a1abb8c
member_sha256: 74fb88b3c086bcc040265cf7cbb817111b9b1c613867a0912a83aca4710ecd4d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Path.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Path:GetWaypoints — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#path) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Path:GetWaypoints() -> Array
```

Returns an array of points in the path.

This method returns an array of all the
[PathWaypoints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/PathWaypoint.md) in a `Path` as computed by
[ComputeAsync()](ComputeAsync%20-%20method.md).

Each waypoint in the array specifies a [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) position and
[PathWaypointAction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PathWaypointAction.md) to take when the waypoint is reached. The array
is arranged in the order of waypoints from the path start to path end.

If a path could not be computed, this function will return an empty array.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Array`

An array of [PathWaypoints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/PathWaypoint.md) ordered from path
start to path end.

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Path-GetWaypoints1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Path.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Path#GetWaypoints) · [Exact member record](../../../Records/Members/d58f02dee28a28818c8e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
