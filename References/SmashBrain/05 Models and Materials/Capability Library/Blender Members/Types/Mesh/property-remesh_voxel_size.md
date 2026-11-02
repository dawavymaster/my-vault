---
title: "bpy.types.Mesh.remesh_voxel_size (property)"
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
symbol_key: "Mesh:property:remesh_voxel_size"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "9c63e79e209a10a33ebbc6af3de71c346b0b97418a898ab39150eaef77f8db2e"
source_json_path: "types.Mesh.own_properties[20]"
---

# bpy.types.Mesh.remesh\_voxel\_size (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Mesh.md) · [Subject](../../Subjects/Mesh%20and%20Geometry%20Data.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Size of the voxel in object space used for volume evaluation. Lower values preserve finer details.

## Property metadata

- `identifier`: `"remesh_voxel_size"`
- `name`: `"Voxel Size"`
- `type`: `"FLOAT"`
- `subtype`: `"DISTANCE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"LENGTH"`
- `hard_min`: `9.999999747378752e-05`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `9.999999747378752e-05`
- `soft_max`: `3.4028234663852886e+38`
- `step`: `0.009999999776482582`
- `precision`: `4`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `0.10000000149011612`

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `9c63e79e209a10a33ebbc6af3de71c346b0b97418a898ab39150eaef77f8db2e`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_mesh.cc:2903](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_mesh.cc#L2903) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_mesh.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
