---
title: "bpy.types.Scene.keying_sets_all (property)"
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
symbol_key: "Scene:property:keying_sets_all"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "ae0eec398aa65f82e38759a1d9f3b23e1f9b7a2dc813bb35247963982bfd3f8f"
source_json_path: "types.Scene.own_properties[28]"
---

# bpy.types.Scene.keying\_sets\_all (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Scene.md) · [Subject](../../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> All Keying Sets available for use (Builtins and Absolute Keying Sets for this Scene)

## Property metadata

- `identifier`: `"keying_sets_all"`
- `name`: `"All Keying Sets"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"KeyingSet"`
- `srna`: `"KeyingSetsAll"`

## Recorded type relationships

- [keying\_sets\_all.fixed\_type → KeyingSet](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/KeyingSet.md) · [documented own members](../KeyingSet/INDEX.md)
- [keying\_sets\_all.srna → KeyingSetsAll](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/KeyingSetsAll.md) · [documented own members](../KeyingSetsAll/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `ae0eec398aa65f82e38759a1d9f3b23e1f9b7a2dc813bb35247963982bfd3f8f`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_scene.cc:8540](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_scene.cc#L8540) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_scene.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
