---
title: "bpy.types.AssetRepresentation.id_type (property)"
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
symbol_key: "AssetRepresentation:property:id_type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "eaee93b54e54b4f02ae216e179c89daaec59de9a1948d1497c7bbd2ccc91d209"
source_json_path: "types.AssetRepresentation.own_properties[2]"
---

# bpy.types.AssetRepresentation.id\_type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/AssetRepresentation.md) · [Subject](../../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> The type of the data-block, if the asset represents one ('NONE' otherwise)

## Property metadata

- `identifier`: `"id_type"`
- `name`: `"Data-block Type"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"ACTION"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| ACTION | Action |  | 17217 |
| ARMATURE | Armature |  | 21057 |
| BRUSH | Brush |  | 21058 |
| CACHEFILE | Cache File |  | 17987 |
| CAMERA | Camera |  | 16707 |
| COLLECTION | Collection |  | 21063 |
| CURVE | Curve |  | 21827 |
| CURVES | Curves |  | 22083 |
| FONT | Font |  | 18006 |
| GREASEPENCIL | Grease Pencil |  | 17479 |
| GREASEPENCIL\_V3 | Grease Pencil v3 |  | 20551 |
| IMAGE | Image |  | 19785 |
| KEY | Key |  | 17739 |
| LATTICE | Lattice |  | 21580 |
| LIBRARY | Library |  | 18764 |
| LIGHT | Light |  | 16716 |
| LIGHT\_PROBE | Light Probe |  | 20556 |
| LINESTYLE | Line Style |  | 21324 |
| MASK | Mask |  | 21325 |
| MATERIAL | Material |  | 16717 |
| MESH | Mesh |  | 17741 |
| META | Metaball |  | 16973 |
| MOVIECLIP | Movie Clip |  | 17229 |
| NODETREE | Node Tree |  | 21582 |
| OBJECT | Object |  | 16975 |
| PAINTCURVE | Paint Curve |  | 17232 |
| PALETTE | Palette |  | 19536 |
| PARTICLE | Particle |  | 16720 |
| POINTCLOUD | Point Cloud |  | 21584 |
| SCENE | Scene |  | 17235 |
| SCREEN | Screen |  | 21075 |
| SOUND | Sound |  | 20307 |
| SPEAKER | Speaker |  | 19283 |
| TEXT | Text |  | 22612 |
| TEXTURE | Texture |  | 17748 |
| VOLUME | Volume |  | 20310 |
| WINDOWMANAGER | Window Manager |  | 19799 |
| WORKSPACE | Workspace |  | 21335 |
| WORLD | World |  | 20311 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `eaee93b54e54b4f02ae216e179c89daaec59de9a1948d1497c7bbd2ccc91d209`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_asset.cc:646](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_asset.cc#L646) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_asset.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
