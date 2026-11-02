---
title: "bpy.types.Object.rotation_axis_angle (property)"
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
symbol_key: "Object:property:rotation_axis_angle"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "d5b246dac1ada45e7b963659c88c6c79e19afe8aee1d308ac28c825c235ecdc5"
source_json_path: "types.Object.own_properties[16]"
---

# bpy.types.Object.rotation\_axis\_angle (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Object.md) · [Subject](../../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Angle of Rotation for Axis-Angle rotation representation

## Property metadata

- `identifier`: `"rotation_axis_angle"`
- `name`: `"Axis-Angle Rotation"`
- `type`: `"FLOAT"`
- `subtype`: `"AXISANGLE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `4`
- `array_dimensions`: `[4,0,0]`
- `unit`: `"NONE"`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-10000.0`
- `soft_max`: `10000.0`
- `step`: `10.0`
- `precision`: `3`
- `default_array`: `[0.0,0.0,1.0,0.0]`
- `srna`: `null`
- `default`: `0.0`

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `d5b246dac1ada45e7b963659c88c6c79e19afe8aee1d308ac28c825c235ecdc5`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_object.cc:2914](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_object.cc#L2914) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_object.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
