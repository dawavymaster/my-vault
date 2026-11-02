---
title: "bpy.types.LightProbe.clip_start (property)"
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
symbol_key: "LightProbe:property:clip_start"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "bc74e211ec2f729efdfa5c87e42cc909b0edd8bc1b5e680b5031abc8d37ee889"
source_json_path: "types.LightProbe.own_properties[1]"
---

# bpy.types.LightProbe.clip\_start (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/LightProbe.md) · [Subject](../../Subjects/Rendering%20Camera%20and%20Lighting.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Probe clip start, below which objects will not appear in reflections

## Property metadata

- `identifier`: `"clip_start"`
- `name`: `"Clip Start"`
- `type`: `"FLOAT"`
- `subtype`: `"DISTANCE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"LENGTH"`
- `hard_min`: `9.999999974752427e-07`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0010000000474974513`
- `soft_max`: `3.4028234663852886e+38`
- `step`: `10.0`
- `precision`: `3`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `0.800000011920929`

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `bc74e211ec2f729efdfa5c87e42cc909b0edd8bc1b5e680b5031abc8d37ee889`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_lightprobe.cc:84](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_lightprobe.cc#L84) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_lightprobe.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
