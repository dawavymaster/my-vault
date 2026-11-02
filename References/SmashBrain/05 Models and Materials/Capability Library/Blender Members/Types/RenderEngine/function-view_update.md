---
title: "bpy.types.RenderEngine.view_update (function)"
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
symbol_key: "RenderEngine:function:view_update"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "398db5a270c91ff077fdb22bcb7963525e58fc311a465bfb3d45012e4d759b28"
source_json_path: "types.RenderEngine.own_functions[5]"
---

# bpy.types.RenderEngine.view\_update (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/RenderEngine.md) · [Subject](../../Subjects/Rendering%20Camera%20and%20Lighting.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Update on data changes for viewport render

## Function metadata

- `identifier`: `"view_update"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `true`
- `is_registered_optional`: `true`

## Parameters in recorded order

### 1. context — input

- `identifier`: `"context"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Context"`
- `srna`: `null`

### 2. depsgraph — input

- `identifier`: `"depsgraph"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Depsgraph"`
- `srna`: `null`

## Recorded type relationships

- [context.fixed\_type → Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md) · [documented own members](../Context/INDEX.md)
- [depsgraph.fixed\_type → Depsgraph](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Depsgraph.md) · [documented own members](../Depsgraph/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `398db5a270c91ff077fdb22bcb7963525e58fc311a465bfb3d45012e4d759b28`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_render.cc:546](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_render.cc#L546) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_render.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
