---
title: "bpy.types.ColorManagedViewSettings.white_balance_temperature (property)"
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
symbol_key: "ColorManagedViewSettings:property:white_balance_temperature"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "13d943d317bd2443e3091ac522ebbd758a50ca30bc1a1441823f7c3c51770103"
source_json_path: "types.ColorManagedViewSettings.own_properties[7]"
---

# bpy.types.ColorManagedViewSettings.white\_balance\_temperature (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ColorManagedViewSettings.md) · [Subject](../../Subjects/Materials%20Images%20and%20Textures.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Color temperature of the scene's white point

## Property metadata

- `identifier`: `"white_balance_temperature"`
- `name`: `"Temperature"`
- `type`: `"FLOAT"`
- `subtype`: `"COLOR_TEMPERATURE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"COLOR_TEMPERATURE"`
- `hard_min`: `1800.0`
- `hard_max`: `100000.0`
- `soft_min`: `2000.0`
- `soft_max`: `11000.0`
- `step`: `100.0`
- `precision`: `0`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `6500.0`

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `13d943d317bd2443e3091ac522ebbd758a50ca30bc1a1441823f7c3c51770103`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_color.cc:1291](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_color.cc#L1291) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_color.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
