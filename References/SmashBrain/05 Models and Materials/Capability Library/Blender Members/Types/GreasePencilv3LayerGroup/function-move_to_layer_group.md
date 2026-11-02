---
title: "bpy.types.GreasePencilv3LayerGroup.move_to_layer_group (function)"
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
symbol_key: "GreasePencilv3LayerGroup:function:move_to_layer_group"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "14e31df88b6586ee0c10e33dac344453dddd16bd4d92dfd0e5b5c7ccfb57f0ad"
source_json_path: "types.GreasePencilv3LayerGroup.own_functions[5]"
---

# bpy.types.GreasePencilv3LayerGroup.move\_to\_layer\_group (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GreasePencilv3LayerGroup.md) · [Subject](../../Subjects/Mesh%20and%20Geometry%20Data.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Move a layer group into a parent layer group

## Function metadata

- `identifier`: `"move_to_layer_group"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. layer\_group — input

> The layer group to move

- `identifier`: `"layer_group"`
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
- `fixed_type`: `"GreasePencilLayerGroup"`
- `srna`: `null`

### 2. parent\_group — input

> The parent layer group the layer group will be moved into (use None for the main stack)

- `identifier`: `"parent_group"`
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
- `fixed_type`: `"GreasePencilLayerGroup"`
- `srna`: `null`

## Recorded type relationships

- [layer\_group.fixed\_type → GreasePencilLayerGroup](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GreasePencilLayerGroup.md) · [documented own members](../GreasePencilLayerGroup/INDEX.md)
- [parent\_group.fixed\_type → GreasePencilLayerGroup](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GreasePencilLayerGroup.md) · [documented own members](../GreasePencilLayerGroup/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `14e31df88b6586ee0c10e33dac344453dddd16bd4d92dfd0e5b5c7ccfb57f0ad`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_grease\_pencil.cc:1296](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_grease_pencil.cc#L1296) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_grease_pencil.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
