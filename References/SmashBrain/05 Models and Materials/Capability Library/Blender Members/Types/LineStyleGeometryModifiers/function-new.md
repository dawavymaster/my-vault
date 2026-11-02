---
title: "bpy.types.LineStyleGeometryModifiers.new (function)"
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
symbol_key: "LineStyleGeometryModifiers:function:new"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "51af864e1f3cd1a6e1a351aa4ecc54592b74f26cba58a707c6c36428263bd783"
source_json_path: "types.LineStyleGeometryModifiers.own_functions[0]"
---

# bpy.types.LineStyleGeometryModifiers.new (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/LineStyleGeometryModifiers.md) · [Subject](../../Subjects/Rendering%20Camera%20and%20Lighting.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Add a geometry modifier to line style

## Function metadata

- `identifier`: `"new"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. name — input

> New name for the geometry modifier (not unique)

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
- `default`: `"GeometryModifier"`

### 2. type — input

> Geometry modifier type to add

- `identifier`: `"type"`
- `name`: `""`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"2D_OFFSET"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| 2D\_OFFSET | 2D Offset |  | 17 |
| 2D\_TRANSFORM | 2D Transform |  | 18 |
| BACKBONE\_STRETCHER | Backbone Stretcher |  | 11 |
| BEZIER\_CURVE | Bézier Curve |  | 6 |
| BLUEPRINT | Blueprint |  | 16 |
| GUIDING\_LINES | Guiding Lines |  | 15 |
| PERLIN\_NOISE\_1D | Perlin Noise 1D |  | 9 |
| PERLIN\_NOISE\_2D | Perlin Noise 2D |  | 10 |
| POLYGONIZATION | Polygonization |  | 14 |
| SAMPLING | Sampling |  | 5 |
| SIMPLIFICATION | Simplification |  | 22 |
| SINUS\_DISPLACEMENT | Sinus Displacement |  | 7 |
| SPATIAL\_NOISE | Spatial Noise |  | 8 |
| TIP\_REMOVER | Tip Remover |  | 12 |

### 3. modifier — output

> Newly added geometry modifier

- `identifier`: `"modifier"`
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
- `fixed_type`: `"LineStyleGeometryModifier"`
- `srna`: `null`

## Recorded type relationships

- [modifier.fixed\_type → LineStyleGeometryModifier](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/LineStyleGeometryModifier.md) · [documented own members](../LineStyleGeometryModifier/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `51af864e1f3cd1a6e1a351aa4ecc54592b74f26cba58a707c6c36428263bd783`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_linestyle.cc:1730](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_linestyle.cc#L1730) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_linestyle.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
