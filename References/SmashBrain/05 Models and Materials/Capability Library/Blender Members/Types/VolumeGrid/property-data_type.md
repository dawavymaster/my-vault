---
title: "bpy.types.VolumeGrid.data_type (property)"
tags: ["blender-api","symbol-reference","imported-metadata"]
date: "2026-10-17"
status: "reference-metadata"
implementation: false
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
evidence: "imported-rna-metadata-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
member_kind: "property"
symbol_key: "VolumeGrid:property:data_type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "0ed3e0ac208bcd6c864f60ed9c724789151be6eddd217d8b29ff48d083818c8a"
source_json_path: "types.VolumeGrid.own_properties[1]"
---

# bpy.types.VolumeGrid.data\_type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/VolumeGrid.md) · [Subject](../../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Data type of voxel values

## Property metadata

- `identifier`: `"data_type"`
- `name`: `"Data Type"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"UNKNOWN"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| BOOLEAN | Boolean | Boolean | 1 |
| FLOAT | Float | Single precision float | 2 |
| DOUBLE | Double | Double precision | 3 |
| INT | Integer | 32-bit integer | 4 |
| INT64 | Integer 64-bit | 64-bit integer | 5 |
| MASK | Mask | No data, boolean mask of active voxels | 6 |
| VECTOR\_FLOAT | Float Vector | 3D float vector | 7 |
| VECTOR\_DOUBLE | Double Vector | 3D double vector | 8 |
| VECTOR\_INT | Integer Vector | 3D integer vector | 9 |
| POINTS | Points (Unsupported) | Points grid, currently unsupported by volume objects | 10 |
| UNKNOWN | Unknown | Unsupported data type | 0 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `0ed3e0ac208bcd6c864f60ed9c724789151be6eddd217d8b29ff48d083818c8a`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_volume.cc:266](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_volume.cc#L266) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_volume.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
