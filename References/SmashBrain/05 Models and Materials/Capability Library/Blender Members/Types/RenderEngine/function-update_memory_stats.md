---
title: "bpy.types.RenderEngine.update_memory_stats (function)"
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
symbol_key: "RenderEngine:function:update_memory_stats"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "e5a786a1e4497c7ca30914fdc4df5d7baa81275bcbf79e62fec72ccc012242a0"
source_json_path: "types.RenderEngine.own_functions[26]"
---

# bpy.types.RenderEngine.update\_memory\_stats (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/RenderEngine.md) · [Subject](../../Subjects/Rendering%20Camera%20and%20Lighting.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Update memory usage statistics

## Function metadata

- `identifier`: `"update_memory_stats"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. memory\_used — input

> Current memory usage in megabytes

- `identifier`: `"memory_used"`
- `name`: `""`
- `type`: `"FLOAT"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `hard_min`: `0.0`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `3.4028234663852886e+38`
- `step`: `1.0`
- `precision`: `3`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `0.0`

### 2. memory\_peak — input

> Peak memory usage in megabytes

- `identifier`: `"memory_peak"`
- `name`: `""`
- `type`: `"FLOAT"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `hard_min`: `0.0`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `3.4028234663852886e+38`
- `step`: `1.0`
- `precision`: `3`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `0.0`

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `e5a786a1e4497c7ca30914fdc4df5d7baa81275bcbf79e62fec72ccc012242a0`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_render.cc:546](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_render.cc#L546) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_render.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
