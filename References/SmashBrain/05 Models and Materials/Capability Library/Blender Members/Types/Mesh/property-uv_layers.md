---
title: "bpy.types.Mesh.uv_layers (property)"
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
symbol_key: "Mesh:property:uv_layers"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "045dd491f3f2fbae9ced6aa94d92972537f02e87971c0d2a3a1556b27cf54ee0"
source_json_path: "types.Mesh.own_properties[11]"
---

# bpy.types.Mesh.uv\_layers (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Mesh.md) · [Subject](../../Subjects/Mesh%20and%20Geometry%20Data.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> All UV loop layers

## Property metadata

- `identifier`: `"uv_layers"`
- `name`: `"UV Loop Layers"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"MeshUVLoopLayer"`
- `srna`: `"UVLoopLayers"`

## Recorded type relationships

- [uv\_layers.fixed\_type → MeshUVLoopLayer](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/MeshUVLoopLayer.md) · [documented own members](../MeshUVLoopLayer/INDEX.md)
- [uv\_layers.srna → UVLoopLayers](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/UVLoopLayers.md) · [documented own members](../UVLoopLayers/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `045dd491f3f2fbae9ced6aa94d92972537f02e87971c0d2a3a1556b27cf54ee0`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_mesh.cc:2903](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_mesh.cc#L2903) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_mesh.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
