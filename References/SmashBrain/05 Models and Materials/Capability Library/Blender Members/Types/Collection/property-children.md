---
title: "bpy.types.Collection.children (property)"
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
symbol_key: "Collection:property:children"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "9a0ae259bab28092ffccf3750835bbf7c75021185f75218c6d5f9d6be0bbf2c4"
source_json_path: "types.Collection.own_properties[3]"
---

# bpy.types.Collection.children (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Collection.md) · [Subject](../../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Collections that are immediate children of this collection

## Property metadata

- `identifier`: `"children"`
- `name`: `"Children"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Collection"`
- `srna`: `"CollectionChildren"`

## Recorded type relationships

- [children.fixed\_type → Collection](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Collection.md) · [documented own members](INDEX.md)
- [children.srna → CollectionChildren](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/CollectionChildren.md) · [documented own members](../CollectionChildren/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `9a0ae259bab28092ffccf3750835bbf7c75021185f75218c6d5f9d6be0bbf2c4`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_collection.cc:633](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_collection.cc#L633) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_collection.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
