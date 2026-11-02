---
title: "bpy.types.BlendData.grease_pencils (property)"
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
symbol_key: "BlendData:property:grease_pencils"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "8f73d69031de2ad6dd69efe3ba944ba496387a0ab74f2efc50286351d021e979"
source_json_path: "types.BlendData.own_properties[32]"
---

# bpy.types.BlendData.grease\_pencils (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/BlendData.md) · [Subject](../../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Annotation data-blocks (legacy Grease Pencil)

## Property metadata

- `identifier`: `"grease_pencils"`
- `name`: `"Annotation"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"GreasePencil"`
- `srna`: `"BlendDataGreasePencils"`

## Recorded type relationships

- [grease\_pencils.fixed\_type → GreasePencil](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GreasePencil.md) · [documented own members](../GreasePencil/INDEX.md)
- [grease\_pencils.srna → BlendDataGreasePencils](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/BlendDataGreasePencils.md) · [documented own members](../BlendDataGreasePencils/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `8f73d69031de2ad6dd69efe3ba944ba496387a0ab74f2efc50286351d021e979`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_main.cc:406](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_main.cc#L406) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_main.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
