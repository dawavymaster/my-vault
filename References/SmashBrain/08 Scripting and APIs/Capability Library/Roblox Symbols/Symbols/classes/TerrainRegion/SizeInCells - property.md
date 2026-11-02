---
title: TerrainRegion.SizeInCells — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TerrainRegion/properties/TerrainRegion.SizeInCells
owner: TerrainRegion
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TerrainRegion.yaml
source_sha256: b089fc7067150b1c66240b722e6146b98903cf8e9a819890db31c751e84638c5
member_sha256: 8bd59d73a9925b53fe65dd9c4b660d4cd2ad4bbe379ff1e65afffdf7715af240
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TerrainRegion.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TerrainRegion.SizeInCells — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TerrainRegion.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#terrainregion) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TerrainRegion.SizeInCells: Vector3
```

The size of this TerrainRegion in cells.

Returns a [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) whose components indicate the number of
terrain cells along each axis of the stored region. Each terrain cell
occupies 4 studs in world space, so multiplying by 4 gives the region's
world-space dimensions. The value is set when the region is captured by
[Terrain:CopyRegion()](../Terrain/CopyRegion%20-%20method.md) and cannot be changed afterward.

**Type:** `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Environment"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TerrainRegion.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TerrainRegion#SizeInCells) · [Exact member record](../../../Records/Members/93d4e4c3dc5186e08128.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
