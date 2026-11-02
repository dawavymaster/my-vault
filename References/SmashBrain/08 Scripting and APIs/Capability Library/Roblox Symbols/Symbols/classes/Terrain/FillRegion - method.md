---
title: Terrain:FillRegion — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Terrain/methods/Terrain:FillRegion
owner: Terrain
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Terrain.yaml
source_sha256: 0ba0204989857705ff6955de82b2754f028903173ed42df3f1f5089db7459f77
member_sha256: 94c0e9eb7ff08498c5a09af12e0468f6724a7ebc3eee795b28912f5f85c85222
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Terrain.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Terrain:FillRegion — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#terrain) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md).

### Declaration

```text
Terrain:FillRegion(region: Region3, resolution: float, material: Material) -> ()
```

Fills a [Region3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Region3.md) space with smooth terrain.

Fills an axis-aligned [Region3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Region3.md) volume of smooth terrain with the
specified [Material](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Material.md) at full occupancy. The `resolution` parameter
must be exactly `4`. The region must be aligned to the voxel grid; use
[Region3:ExpandToGrid()](../../datatypes/Region3/ExpandToGrid%20-%20method.md) to align a region before calling.

### Parameters

**region** — `Region3` — [Region3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Region3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Region3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Region3.md) to fill, which must be aligned to the voxel
grid.

**resolution** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The voxel resolution; must be exactly `4`.

**material** — `Material` — [Material](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Material.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Material](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Material.md) to fill the region with.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Environment"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Terrain.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Terrain#FillRegion) · [Exact member record](../../../Records/Members/cab013ba39cde2ba8a57.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
