---
title: "bpy.types.Object.type (property)"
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
symbol_key: "Object:property:type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "f045bb157a241507dbb2f7095a497c8ad9ec0889a89a754ce80431ff2858430c"
source_json_path: "types.Object.own_properties[1]"
---

# bpy.types.Object.type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Object.md) · [Subject](../../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Type of object

## Property metadata

- `identifier`: `"type"`
- `name`: `"Type"`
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
- `default`: `"EMPTY"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| MESH | Mesh |  | 1 |
| CURVE | Curve |  | 2 |
| SURFACE | Surface |  | 3 |
| META | Metaball |  | 5 |
| FONT | Text |  | 4 |
| CURVES | Hair Curves |  | 27 |
| POINTCLOUD | Point Cloud |  | 28 |
| VOLUME | Volume |  | 29 |
| GPENCIL | Grease Pencil |  | 26 |
| GREASEPENCIL | Grease Pencil v3 |  | 30 |
| ARMATURE | Armature |  | 25 |
| LATTICE | Lattice |  | 22 |
| EMPTY | Empty |  | 0 |
| LIGHT | Light |  | 10 |
| LIGHT\_PROBE | Light Probe |  | 13 |
| CAMERA | Camera |  | 11 |
| SPEAKER | Speaker |  | 12 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `f045bb157a241507dbb2f7095a497c8ad9ec0889a89a754ce80431ff2858430c`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_object.cc:2914](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_object.cc#L2914) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_object.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
