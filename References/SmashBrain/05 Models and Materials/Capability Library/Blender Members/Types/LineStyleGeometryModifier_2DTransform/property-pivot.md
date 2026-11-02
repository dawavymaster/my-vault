---
title: "bpy.types.LineStyleGeometryModifier_2DTransform.pivot (property)"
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
symbol_key: "LineStyleGeometryModifier_2DTransform:property:pivot"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "31b88be0b5e42130c46a3778add31f9cacfa56bde9f426aa9d17bf2e18e37977"
source_json_path: "types.LineStyleGeometryModifier_2DTransform.own_properties[3]"
---

# bpy.types.LineStyleGeometryModifier\_2DTransform.pivot (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/LineStyleGeometryModifier_2DTransform.md) · [Subject](../../Subjects/Rendering%20Camera%20and%20Lighting.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Pivot of scaling and rotation operations

## Property metadata

- `identifier`: `"pivot"`
- `name`: `"Pivot"`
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
- `default`: `"CENTER"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| CENTER | Stroke Center |  | 1 |
| START | Stroke Start |  | 2 |
| END | Stroke End |  | 3 |
| PARAM | Stroke Point Parameter |  | 4 |
| ABSOLUTE | Absolute 2D Point |  | 5 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `31b88be0b5e42130c46a3778add31f9cacfa56bde9f426aa9d17bf2e18e37977`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_linestyle.cc:1548](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_linestyle.cc#L1548) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_linestyle.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
