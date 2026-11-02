---
title: "bpy.types.GreasePencilLayer.mask_layers (property)"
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
symbol_key: "GreasePencilLayer:property:mask_layers"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "6482e185c21cc53b4706c1afb3ab13229c1ef7f6389b055ae37b6c112bea236e"
source_json_path: "types.GreasePencilLayer.own_properties[2]"
---

# bpy.types.GreasePencilLayer.mask\_layers (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GreasePencilLayer.md) · [Subject](../../Subjects/Mesh%20and%20Geometry%20Data.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> List of Masking Layers

## Property metadata

- `identifier`: `"mask_layers"`
- `name`: `"Masks"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"GreasePencilLayerMask"`
- `srna`: `"GreasePencilLayerMasks"`

## Recorded type relationships

- [mask\_layers.fixed\_type → GreasePencilLayerMask](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GreasePencilLayerMask.md) · [documented own members](../GreasePencilLayerMask/INDEX.md)
- [mask\_layers.srna → GreasePencilLayerMasks](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GreasePencilLayerMasks.md) · [documented own members](../GreasePencilLayerMasks/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `6482e185c21cc53b4706c1afb3ab13229c1ef7f6389b055ae37b6c112bea236e`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_grease\_pencil.cc:927](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_grease_pencil.cc#L927) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_grease_pencil.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
