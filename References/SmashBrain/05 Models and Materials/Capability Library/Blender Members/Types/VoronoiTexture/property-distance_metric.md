---
title: "bpy.types.VoronoiTexture.distance_metric (property)"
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
symbol_key: "VoronoiTexture:property:distance_metric"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "51842d50c9966997541a2a3aa9696f194d7ad9268ee5ae915ebd12ebda453833"
source_json_path: "types.VoronoiTexture.own_properties[5]"
---

# bpy.types.VoronoiTexture.distance\_metric (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/VoronoiTexture.md) · [Subject](../../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Algorithm used to calculate distance of sample points to feature points

## Property metadata

- `identifier`: `"distance_metric"`
- `name`: `"Distance Metric"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"DISTANCE"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| DISTANCE | Actual Distance | sqrt(x\*x+y\*y+z\*z) | 0 |
| DISTANCE\_SQUARED | Distance Squared | (x\*x+y\*y+z\*z) | 1 |
| MANHATTAN | Manhattan | The length of the distance in axial directions | 2 |
| CHEBYCHEV | Chebychev | The length of the longest Axial journey | 3 |
| MINKOVSKY\_HALF | Minkowski 1/2 | Set Minkowski variable to 0.5 | 4 |
| MINKOVSKY\_FOUR | Minkowski 4 | Set Minkowski variable to 4 | 5 |
| MINKOVSKY | Minkowski | Use the Minkowski function to calculate distance (exponent value determines the shape of the boundaries) | 6 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `51842d50c9966997541a2a3aa9696f194d7ad9268ee5ae915ebd12ebda453833`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_texture.cc:1438](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_texture.cc#L1438) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_texture.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
