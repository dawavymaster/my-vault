---
title: "bpy.types.VertexWeightProximityModifier.falloff_type (property)"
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
symbol_key: "VertexWeightProximityModifier:property:falloff_type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "60c022528f2d8fa0031b1370f14f165d0abd17b400a68bdb3894c842238ea36f"
source_json_path: "types.VertexWeightProximityModifier.own_properties[6]"
---

# bpy.types.VertexWeightProximityModifier.falloff\_type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/VertexWeightProximityModifier.md) · [Subject](../../Subjects/Mesh%20and%20Geometry%20Data.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> How weights are mapped to their new values

## Property metadata

- `identifier`: `"falloff_type"`
- `name`: `"Falloff Type"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"LINEAR"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| LINEAR | Linear | Null action | 0 |
| CURVE | Custom Curve |  | 1 |
| SHARP | Sharp |  | 2 |
| SMOOTH | Smooth |  | 3 |
| ROOT | Root |  | 4 |
| ICON\_SPHERECURVE | Sphere |  | 7 |
| RANDOM | Random |  | 8 |
| STEP | Median Step | Map all values below 0.5 to 0.0, and all others to 1.0 | 9 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `60c022528f2d8fa0031b1370f14f165d0abd17b400a68bdb3894c842238ea36f`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_modifier.cc:6184](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_modifier.cc#L6184) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_modifier.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
