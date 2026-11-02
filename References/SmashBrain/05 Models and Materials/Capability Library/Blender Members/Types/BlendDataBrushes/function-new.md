---
title: "bpy.types.BlendDataBrushes.new (function)"
tags: ["blender-api","symbol-reference","imported-metadata"]
date: "2026-10-17"
status: "reference-metadata"
implementation: false
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
evidence: "imported-rna-metadata-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
member_kind: "function"
symbol_key: "BlendDataBrushes:function:new"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "1692ff495dbf75919f0cd67c41474bca87c90c45084aa5dac7df316aa23b8ce3"
source_json_path: "types.BlendDataBrushes.own_functions[0]"
---

# bpy.types.BlendDataBrushes.new (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/BlendDataBrushes.md) · [Subject](../../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Add a new brush to the main database

## Function metadata

- `identifier`: `"new"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. name — input

> New name for the data-block

- `identifier`: `"name"`
- `name`: `""`
- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"Brush"`

### 2. mode — input

> Paint Mode for the new brush

- `identifier`: `"mode"`
- `name`: `""`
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
- `default`: `"TEXTURE_PAINT"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| OBJECT | Object Mode |  | 0 |
| EDIT | Edit Mode |  | 1 |
| POSE | Pose Mode |  | 64 |
| SCULPT | Sculpt Mode |  | 2 |
| VERTEX\_PAINT | Vertex Paint |  | 4 |
| WEIGHT\_PAINT | Weight Paint |  | 8 |
| TEXTURE\_PAINT | Texture Paint |  | 16 |
| PARTICLE\_EDIT | Particle Edit |  | 32 |
| EDIT\_GPENCIL | Edit Mode | Edit Grease Pencil Strokes | 128 |
| SCULPT\_GREASE\_PENCIL | Sculpt Mode | Sculpt Grease Pencil Strokes | 512 |
| PAINT\_GREASE\_PENCIL | Draw Mode | Paint Grease Pencil Strokes | 256 |
| WEIGHT\_GREASE\_PENCIL | Weight Paint | Grease Pencil Weight Paint Strokes | 1024 |
| VERTEX\_GREASE\_PENCIL | Vertex Paint | Grease Pencil Vertex Paint Strokes | 2048 |
| SCULPT\_CURVES | Sculpt Mode |  | 4096 |

### 3. brush — output

> New brush data-block

- `identifier`: `"brush"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Brush"`
- `srna`: `null`

## Recorded type relationships

- [brush.fixed\_type → Brush](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Brush.md) · [documented own members](../Brush/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `1692ff495dbf75919f0cd67c41474bca87c90c45084aa5dac7df316aa23b8ce3`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_main\_api.cc:1557](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_main_api.cc#L1557) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_main_api.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
