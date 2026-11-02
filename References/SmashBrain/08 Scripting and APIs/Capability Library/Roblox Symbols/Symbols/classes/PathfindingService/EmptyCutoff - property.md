---
title: PathfindingService.EmptyCutoff — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PathfindingService/properties/PathfindingService.EmptyCutoff
owner: PathfindingService
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PathfindingService.yaml
source_sha256: 04354dfc9b854189540733bda58ca08760e487f82a74de280d9352178ff12be9
member_sha256: 7fa24f4e2536b1c31952c91aa8a65d3eddeca0029e753c558375c7a5878ef41a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PathfindingService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PathfindingService.EmptyCutoff — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PathfindingService.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#pathfindingservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PathfindingService.EmptyCutoff: float
```

Sets the percent of a voxel has to be occupied to be considered empty.
Defaults to 0.16.

This function worked with the legacy pathfinding system. The pathfinding
system currently uses a navigation grid and the EmptyCutoff is unused.

When the [PathfindingService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PathfindingService.md) computes a path using
[PathfindingService:ComputeRawPathAsync()](ComputeRawPathAsync%20-%20method.md) or
[PathfindingService:ComputeRawPathAsync()](ComputeRawPathAsync%20-%20method.md) it uses the voxel
representation of the world. A voxel is one cube in a grid overlaid on the
world. In this case the voxels being used are 4x4x4. This property sets
the percent of a voxel has to be occupied to be considered empty. Defaults
to 0.16.

### Deprecation notice

This property is deprecated, since the legacy pathfinding system using it
has since been removed. Do not use it for new work.

**Type:** `float`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated",
    "Deprecated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": false
  },
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PathfindingService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PathfindingService#EmptyCutoff) · [Exact member record](../../../Records/Members/ef31eec0c691bcac0ca9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
