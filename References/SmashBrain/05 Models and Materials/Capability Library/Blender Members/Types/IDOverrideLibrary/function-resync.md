---
title: "bpy.types.IDOverrideLibrary.resync (function)"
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
symbol_key: "IDOverrideLibrary:function:resync"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "94a7ca92b3b7fb18e7546177c6447fc1318903fb64eb8c3338492d22e679ebf1"
source_json_path: "types.IDOverrideLibrary.own_functions[3]"
---

# bpy.types.IDOverrideLibrary.resync (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/IDOverrideLibrary.md) · [Subject](../../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Resync the data-block and its sub-hierarchy, or the whole hierarchy if requested

## Function metadata

- `identifier`: `"resync"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. success — output

> Whether the resync process was successful or not

- `identifier`: `"success"`
- `name`: `"Success"`
- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `false`

### 2. scene — input

> The scene to operate in (for contextual things like keeping active object active, ensuring all overridden objects remain instantiated, etc.)

- `identifier`: `"scene"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Scene"`
- `srna`: `null`

### 3. view\_layer — input

> The view layer to operate in (same usage as the \`\`scene\`\` data, in case it is not provided the scene's collection will be used instead)

- `identifier`: `"view_layer"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"ViewLayer"`
- `srna`: `null`

### 4. residual\_storage — input

> Collection where to store objects that are instantiated in any other collection anymore (garbage collection, will be created if needed and none is provided)

- `identifier`: `"residual_storage"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Collection"`
- `srna`: `null`

### 5. do\_hierarchy\_enforce — input

> Enforce restoring the dependency hierarchy between data-blocks to match the one from the reference linked hierarchy (WARNING: if some ID pointers have been purposedly overridden, these will be reset to their default value)

- `identifier`: `"do_hierarchy_enforce"`
- `name`: `""`
- `type`: `"BOOLEAN"`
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
- `default_array`: `[]`
- `srna`: `null`
- `default`: `false`

### 6. do\_whole\_hierarchy — input

> Resync the whole hierarchy this data-block belongs to, not only its own sub-hierarchy

- `identifier`: `"do_whole_hierarchy"`
- `name`: `""`
- `type`: `"BOOLEAN"`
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
- `default_array`: `[]`
- `srna`: `null`
- `default`: `false`

## Recorded type relationships

- [scene.fixed\_type → Scene](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Scene.md) · [documented own members](../Scene/INDEX.md)
- [view\_layer.fixed\_type → ViewLayer](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ViewLayer.md) · [documented own members](../ViewLayer/INDEX.md)
- [residual\_storage.fixed\_type → Collection](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Collection.md) · [documented own members](../Collection/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `94a7ca92b3b7fb18e7546177c6447fc1318903fb64eb8c3338492d22e679ebf1`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_ID.cc:2057](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_ID.cc#L2057) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_ID.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
