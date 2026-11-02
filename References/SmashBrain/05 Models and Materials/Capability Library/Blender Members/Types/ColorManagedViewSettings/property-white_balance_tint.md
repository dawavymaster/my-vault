---
title: "bpy.types.ColorManagedViewSettings.white_balance_tint (property)"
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
symbol_key: "ColorManagedViewSettings:property:white_balance_tint"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "44e08cc348bce7b5ae06d7f361f6988a0b48d78b37a30f5d8b9e76d3cea7346b"
source_json_path: "types.ColorManagedViewSettings.own_properties[8]"
---

# bpy.types.ColorManagedViewSettings.white\_balance\_tint (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ColorManagedViewSettings.md) · [Subject](../../Subjects/Materials%20Images%20and%20Textures.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Color tint of the scene's white point (the default of 10 matches daylight)

## Property metadata

- `identifier`: `"white_balance_tint"`
- `name`: `"Tint"`
- `type`: `"FLOAT"`
- `subtype`: `"FACTOR"`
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
- `hard_min`: `-500.0`
- `hard_max`: `500.0`
- `soft_min`: `-150.0`
- `soft_max`: `150.0`
- `step`: `1.0`
- `precision`: `1`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `10.0`

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `44e08cc348bce7b5ae06d7f361f6988a0b48d78b37a30f5d8b9e76d3cea7346b`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_color.cc:1291](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_color.cc#L1291) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_color.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
