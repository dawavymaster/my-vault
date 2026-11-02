---
title: "bpy.types.LineStyleAlphaModifiers.new (function)"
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
symbol_key: "LineStyleAlphaModifiers:function:new"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "93bd02060e89b7a4c76673dbe9070d12bcbcfc52a86aac5b465362e71980ae86"
source_json_path: "types.LineStyleAlphaModifiers.own_functions[0]"
---

# bpy.types.LineStyleAlphaModifiers.new (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/LineStyleAlphaModifiers.md) · [Subject](../../Subjects/Rendering%20Camera%20and%20Lighting.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Add a alpha modifier to line style

## Function metadata

- `identifier`: `"new"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. name — input

> New name for the alpha modifier (not unique)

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
- `default`: `"AlphaModifier"`

### 2. type — input

> Alpha modifier type to add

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
- `default`: `"ALONG_STROKE"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| ALONG\_STROKE | Along Stroke |  | 1 |
| CREASE\_ANGLE | Crease Angle |  | 21 |
| CURVATURE\_3D | Curvature 3D |  | 23 |
| DISTANCE\_FROM\_CAMERA | Distance from Camera |  | 2 |
| DISTANCE\_FROM\_OBJECT | Distance from Object |  | 3 |
| MATERIAL | Material |  | 4 |
| NOISE | Noise |  | 20 |
| TANGENT | Tangent |  | 19 |

### 3. modifier — output

> Newly added alpha modifier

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
- `fixed_type`: `"LineStyleAlphaModifier"`
- `srna`: `null`

## Recorded type relationships

- [modifier.fixed\_type → LineStyleAlphaModifier](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/LineStyleAlphaModifier.md) · [documented own members](../LineStyleAlphaModifier/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `93bd02060e89b7a4c76673dbe9070d12bcbcfc52a86aac5b465362e71980ae86`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_linestyle.cc:1651](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_linestyle.cc#L1651) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_linestyle.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
