---
title: Terrain:WriteVoxelChannels — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Terrain/methods/Terrain:WriteVoxelChannels
owner: Terrain
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Terrain.yaml
source_sha256: 0ba0204989857705ff6955de82b2754f028903173ed42df3f1f5089db7459f77
member_sha256: fb6b79b239b89083b100504f66e6692ef6ce4f5ae371d78028d9c0eb34099817
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Terrain.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Terrain:WriteVoxelChannels — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#terrain) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md).

### Declaration

```text
Terrain:WriteVoxelChannels(region: Region3, resolution: float, channels: Dictionary) -> ()
```

Sets a region of terrain using a dictionary of voxel channel data.

Sets a region of terrain using a dictionary of per-channel voxel data, the
inverse of [ReadVoxelChannels()](ReadVoxelChannels%20-%20method.md). The
`channels` dictionary maps channel ID strings (`SolidMaterial`,
`SolidOccupancy`, and/or `LiquidOccupancy`) to their respective 3D data
arrays. You may write one or more channels in a single call. The `region`
must be aligned to the voxel grid, `resolution` must be `4`, and the
region cannot exceed 4,194,304 voxels.

### Parameters

**region** — `Region3` — [Region3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Region3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Target region to write to. Must be aligned to the voxel grid. Will
throw an error if region is too large; limit is currently 4194304
voxels&sup3;.

**resolution** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Voxel resolution. Must be `4`.

**channels** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Dictionary of voxel data similar to the return value of
[ReadVoxelChannels()](ReadVoxelChannels%20-%20method.md). Keys
represent each channel ID with their respective value as an array of
3D data. The dictionary can support single or multiple channel inputs.

- `SolidMaterial` — The [Material](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Material.md) material of the voxel. Note
  that [Water](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Material.md) is not supported anymore; instead, a
  voxel that contains only water should be entered as
  `SolidMaterial = Enum.Material.Air, LiquidOccupancy = x`, where `x`
  is a number between `0` (exclusive) and `1` (inclusive).
- `SolidOccupancy` — The occupancy of the voxel's material as
  specified in the `SolidMaterial` channel. This should be a value
  between `0` (empty) and `1` (full).
- `LiquidOccupancy` — Specifies the occupancy of the
  [Water](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Material.md) material in a voxel as a value between `0` (no
  water) and `1` (full of water). If the `SolidOccupancy` is 1 and the
  `SolidMaterial` is not [Air](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Material.md), this will be `0`.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "CustomLuaState"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Environment"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "terrain-writevoxelchannels-example"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Terrain.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Terrain#WriteVoxelChannels) · [Exact member record](../../../Records/Members/bb98fab32fff0ea9f230.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
