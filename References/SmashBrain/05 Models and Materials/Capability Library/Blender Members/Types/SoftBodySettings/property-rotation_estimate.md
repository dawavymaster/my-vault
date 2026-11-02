---
title: "bpy.types.SoftBodySettings.rotation_estimate (property)"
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
symbol_key: "SoftBodySettings:property:rotation_estimate"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "692045aa667ef944dc30fb5259ba209e512a5353be2a609b9ab4527ef2aca1e9"
source_json_path: "types.SoftBodySettings.own_properties[33]"
---

# bpy.types.SoftBodySettings.rotation\_estimate (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/SoftBodySettings.md) · [Subject](../../Subjects/Physics%20and%20Simulation.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Estimated rotation matrix

## Property metadata

- `identifier`: `"rotation_estimate"`
- `name`: `"Rotation Matrix"`
- `type`: `"FLOAT"`
- `subtype`: `"MATRIX"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `9`
- `array_dimensions`: `[3,3,0]`
- `unit`: `"NONE"`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-10000.0`
- `soft_max`: `10000.0`
- `step`: `10.0`
- `precision`: `3`
- `default_array`: `[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]`
- `srna`: `null`
- `default`: `0.0`

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `692045aa667ef944dc30fb5259ba209e512a5353be2a609b9ab4527ef2aca1e9`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_object\_force.cc:1859](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_object_force.cc#L1859) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_object_force.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
