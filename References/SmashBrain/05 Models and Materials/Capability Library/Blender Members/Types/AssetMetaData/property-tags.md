---
title: "bpy.types.AssetMetaData.tags (property)"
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
symbol_key: "AssetMetaData:property:tags"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "5be569568ec08235c7891b0172035f0f83664d187e4b2d3e5b8f7ef9480800b5"
source_json_path: "types.AssetMetaData.own_properties[4]"
---

# bpy.types.AssetMetaData.tags (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/AssetMetaData.md) · [Subject](../../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Custom tags (name tokens) for the asset, used for filtering and general asset management

## Property metadata

- `identifier`: `"tags"`
- `name`: `"Tags"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"AssetTag"`
- `srna`: `"AssetTags"`

## Recorded type relationships

- [tags.fixed\_type → AssetTag](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/AssetTag.md) · [documented own members](../AssetTag/INDEX.md)
- [tags.srna → AssetTags](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/AssetTags.md) · [documented own members](../AssetTags/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `5be569568ec08235c7891b0172035f0f83664d187e4b2d3e5b8f7ef9480800b5`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_asset.cc:539](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_asset.cc#L539) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_asset.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
