---
title: "bpy.types.GreasePencilv3LayerGroup.new (function)"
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
symbol_key: "GreasePencilv3LayerGroup:function:new"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "5191ff56f65d755e98b77d4154d4a6471b30619b34fca032d61ddaf9db86ae91"
source_json_path: "types.GreasePencilv3LayerGroup.own_functions[0]"
---

# bpy.types.GreasePencilv3LayerGroup.new (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GreasePencilv3LayerGroup.md) · [Subject](../../Subjects/Mesh%20and%20Geometry%20Data.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Add a new Grease Pencil layer group

## Function metadata

- `identifier`: `"new"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. name — input

> Name of the layer group

- `identifier`: `"name"`
- `name`: `"Name"`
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
- `default`: `"GreasePencilLayerGroup"`

### 2. parent\_group — input

> The parent layer group the new group will be created in (use None for the main stack)

- `identifier`: `"parent_group"`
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
- `fixed_type`: `"GreasePencilLayerGroup"`
- `srna`: `null`

### 3. layer\_group — output

> The newly created layer group

- `identifier`: `"layer_group"`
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
- `fixed_type`: `"GreasePencilLayerGroup"`
- `srna`: `null`

## Recorded type relationships

- [parent\_group.fixed\_type → GreasePencilLayerGroup](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GreasePencilLayerGroup.md) · [documented own members](../GreasePencilLayerGroup/INDEX.md)
- [layer\_group.fixed\_type → GreasePencilLayerGroup](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GreasePencilLayerGroup.md) · [documented own members](../GreasePencilLayerGroup/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `5191ff56f65d755e98b77d4154d4a6471b30619b34fca032d61ddaf9db86ae91`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_grease\_pencil.cc:1296](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_grease_pencil.cc#L1296) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_grease_pencil.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
