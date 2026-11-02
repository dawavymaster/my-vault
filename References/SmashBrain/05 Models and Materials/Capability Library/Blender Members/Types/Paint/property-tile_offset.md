---
title: "bpy.types.Paint.tile_offset (property)"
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
symbol_key: "Paint:property:tile_offset"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "87d64a0f6df0a72df5556b4cd0f1a5c8b7fcd6cd00c30cb6d476e74d99ee66b7"
source_json_path: "types.Paint.own_properties[15]"
---

# bpy.types.Paint.tile\_offset (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Paint.md) · [Subject](../../Subjects/Materials%20Images%20and%20Textures.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Stride at which tiled strokes are copied

## Property metadata

- `identifier`: `"tile_offset"`
- `name`: `"Tiling offset for the X Axis"`
- `type`: `"FLOAT"`
- `subtype`: `"XYZ_LENGTH"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `true`
- `array_length`: `3`
- `array_dimensions`: `[3,0,0]`
- `unit`: `"LENGTH"`
- `hard_min`: `0.009999999776482582`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.009999999776482582`
- `soft_max`: `100.0`
- `step`: `100.0`
- `precision`: `2`
- `default_array`: `[0.0,0.0,0.0]`
- `srna`: `null`
- `default`: `0.0`

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `87d64a0f6df0a72df5556b4cd0f1a5c8b7fcd6cd00c30cb6d476e74d99ee66b7`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_sculpt\_paint.cc:533](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_sculpt_paint.cc#L533) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_sculpt_paint.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
